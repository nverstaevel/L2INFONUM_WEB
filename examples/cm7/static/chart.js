const canvas = document.getElementById("chart");
const message = document.getElementById("message");
let chart = null;

function draw(rows) {
  if (chart) { chart.destroy(); chart = null; }     // one chart per canvas
  if (rows.error) {
    message.textContent = rows.error;
    return;
  }
  message.textContent = "";
  const labels = rows.map(r => r.year);
  const values = rows.map(r => r.loans);
  console.log(labels, values);
  chart = new Chart(canvas, {
    type: "bar",
    data: { labels: labels, datasets: [{ label: "Loans", data: values }] },
    options: { scales: { y: { min: 0 } } }
  });
}

function load() {
  const code = document.getElementById("branch").value;
  fetch("/api/loans?branch=" + encodeURIComponent(code))
    .then(response => response.json())
    .then(draw);
}

document.getElementById("show").addEventListener("click", load);
load();
