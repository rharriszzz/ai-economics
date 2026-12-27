// Same accounting as Booking.price in market.py. Compare on accepted work.
function quote(b, annual) {
  const early = Math.min(b.setup, b.notice);
  const delay = b.setup - early;
  const occupied = b.calls * (b.minutes + early) / 60;
  if (occupied > 8760) return {error: 'Calls plus advance setup exceed a year. Reduce the count or duration.'};
  const accepted = b.calls * Math.max(0, b.minutes - delay) / 60 * b.delivered / 100;
  if (delay > b.latest) return {error: 'Missed start deadline. No billable calls.'};
  if (!accepted) return {error: 'No work delivered inside the window.'};
  const ordinary = b.ordinary / 100 * 8760;
  const sold = Math.min(ordinary, 8760 - occupied);
  const needed = Math.max(annual, ordinary*b.rate) - sold*b.rate + b.extra;
  return {accepted, delay, sold, occupied, needed, floor: needed/accepted};
}
