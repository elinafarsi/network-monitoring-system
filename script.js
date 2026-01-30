fetch("http://127.0.0.1:5000/alerts")
.then(res => res.json())
.then(data => {
  const ul = document.getElementById("alerts");
  data.forEach(a => {
    const li = document.createElement("li");
    li.innerText = `${a.ip} | ${a.reason} | ${a.time}`;
    ul.appendChild(li);
  });
});

fetch("http://127.0.0.1:5000/traffic")
.then(res => res.json())
.then(data => {
  const labels = data.map(d => d.time);
  const values = data.map(d => d.total);

  new Chart(document.getElementById("trafficChart"), {
    type: "line",
    data: {
      labels: labels,
      datasets: [{
        label: "Traffic Volume",
        data: values
      }]
    }
  });
});
