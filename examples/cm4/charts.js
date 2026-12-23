fetch("data/summary.json")
  .then(response => response.json())
  .then(summary => {
    const labels = summary.history.map(p => p.year);
    const values = summary.history.map(p => p.value);

    // The same data twice: only min and max change
    draw("a", labels, values, 90, 96);
    draw("b", labels, values, 0, 100);
  });

function draw(id, labels, values, min, max) {
  new Chart(document.getElementById(id), {
    type: "bar",                       // try "line"
    data: {
      labels: labels,
      datasets: [{ label: "Share of individuals (%)", data: values }]
    },
    options: { scales: { y: { min: min, max: max } } }
  });
}
