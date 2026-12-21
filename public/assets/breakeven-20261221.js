/* Washborne break-even calculator (December 21, 2026, sixteenth publish).
   First year cost = $5,500 installation + about $3,800 for the Mac + $1,000 for each month of support.
   Hours to break even = first year cost divided by the visitor's own hourly figure. Nothing leaves the browser. */
(function () {
  var rate = document.getElementById('be-rate');
  var months = document.getElementById('be-months');
  if (!rate || !months) return;
  var cost = document.getElementById('be-cost');
  var hours = document.getElementById('be-hours');
  var week = document.getElementById('be-week');
  function money(n) { return '$' + n.toLocaleString('en-US'); }
  function update() {
    var total = 5500 + 3800 + 1000 * parseInt(months.value, 10);
    cost.textContent = money(total);
    var r = parseFloat(rate.value);
    if (!(r > 0)) { hours.textContent = 'Enter a figure'; week.textContent = ''; return; }
    var h = Math.ceil(total / r);
    hours.textContent = h.toLocaleString('en-US');
    week.textContent = (h / 52).toFixed(1);
  }
  rate.addEventListener('input', update);
  months.addEventListener('change', update);
  update();
})();
