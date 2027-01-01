"""Build and check the three publications locally. GitHub Actions handles deployment."""
from html.parser import HTMLParser
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "publication"
BASE = "https://rharriszzz.github.io/ai-economics/"
CAPACITY = {"index.html", "capacity.pdf", "minutes.csv", "article.bib", "article.ris",
            "references.bib", "references.ris", "rush.svg"}


def run(folder, *args):
    subprocess.run([sys.executable, *args], cwd=ROOT / folder, check=True)


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.canonical = set(), [], []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                raise ValueError("Duplicate id " + a["id"])
            self.ids.add(a["id"])
        for k in ("href", "src"):
            if a.get(k):
                self.links.append(a[k])
        if a.get("rel") == "canonical":
            self.canonical.append(a["href"])


def verify(files):
    pages = {name: Page(path) for name, path in files.items() if name.endswith(".html")}
    for name, page in pages.items():
        expected = BASE + name.removesuffix("index.html")
        if name != "orbit/calculator-offline.html" and page.canonical != [expected]:
            raise ValueError((name, page.canonical, expected))
        for link in page.links:
            url = urljoin(BASE + name, link)
            if url.startswith("https://github.com/rharriszzz/ai-economics/blob/main/"):
                local = urlsplit(url).path.split("/blob/main/")[1]
                if not (ROOT / local).is_file():
                    raise ValueError((name, local))
            if not url.startswith(BASE):
                continue
            parsed = urlsplit(url[len(BASE):])
            target = parsed.path
            if not target or target.endswith("/"):
                target += "index.html"
            if target not in files or (parsed.fragment and target in pages and
                                       unquote(parsed.fragment) not in pages[target].ids):
                raise ValueError((name, link))
    for name in ("index.html", "orbit/index.html", "capacity/index.html"):
        links = {urljoin(BASE + name, link).removesuffix("index.html") for link in pages[name].links}
        for other in ("", "orbit/", "capacity/"):
            if name != other + "index.html" and BASE + other not in links:
                raise ValueError(f"{name} needs a link to {BASE + other}")


def local_links(html, name):
    """Keep navigation inside the assembled edition, including file:// previews.

    The portable articles retain web links. Only anchors in the complete
    site change. Canonical URLs, citation text and downloads stay intact.
    """
    def relative(match):
        url = urlsplit(match[2])
        path = url.path
        if not path or path.endswith("/"):
            path += "index.html"
        target = posixpath.relpath(path, posixpath.dirname(name) or ".")
        return match[1] + url._replace(path=target).geturl() + '"'
    return re.sub(r'(<a\b[^>]*?\bhref=")' + re.escape(BASE) + r'([^"]*)"', relative, html)


def assemble():
    files = {}
    for section in ("", "orbit", "capacity"):
        directory = ROOT / section / "dist"
        if section == "capacity" and {p.name for p in directory.iterdir()} != CAPACITY:
            raise ValueError("Check capacity downloads")
        for path in directory.iterdir():
            if not path.is_file() or path.is_symlink():
                raise ValueError(path)
            files[(Path(section) / path.name).as_posix()] = path
    verify(files)
    if SITE.is_symlink():
        raise ValueError(SITE)
    for path in SITE.rglob("*"):
        if path.is_symlink() or (path.is_file() and path.relative_to(SITE).as_posix() not in files):
            raise ValueError(f"Unexpected publication file {path}")
    for name, source in files.items():
        target = SITE / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if name.endswith(".html"):
            target.write_text(local_links(source.read_text(encoding="utf-8"), name), encoding="utf-8")
        else:
            shutil.copyfile(source, target)
    verify({name: SITE / name for name in files})
    print(f"Checked and staged {len(files)} public files in {SITE}")


if __name__ == "__main__":
    run(".", "build.py")
    run(".", "-m", "unittest")
    run("orbit", "-m", "unittest")
    run("orbit", "website/build.py")
    run("orbit", "-m", "unittest", "discover", "-s", "website")
    run("capacity", "build_article.py")
    run("capacity", "-m", "unittest")
    assemble()
