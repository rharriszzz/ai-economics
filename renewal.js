// Compare future receipts at the end of the first three years, in dollars.
function renewal(terms, life, volume, energy, price, rent, sale, room) {
  if (life <= 3) return null;
  const site = terms.site + energy;
  const growth = 1 + terms.rate;
  let balance = terms.equipment;
  for (let year = 1; year <= 3; year++)
    balance = balance * growth - (price * volume - site);
  let factor = 0;
  for (let year = 1; year <= life - 3; year++) factor += growth ** -year;
  const value = (rent * volume - site) * factor;
  const match = amount => (amount / factor + site) / volume;
  return {value, alternative: sale + room, matchSale: match(sale + room),
          target: match(balance), surplus: value - balance};
}
