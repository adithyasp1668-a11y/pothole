async function loadHazards() {
    const res = await fetch("http://localhost:5000/hazards");
    const data = await res.json();

    const list = document.getElementById("hazardList");
    list.innerHTML = "";

    data.forEach(h => {
        const li = document.createElement("li");
        li.textContent = `Lat: ${h.latitude}, Lon: ${h.longitude}, Conf: ${h.confidence}`;
        list.appendChild(li);
    });
}
