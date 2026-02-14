fetch("http://localhost:8000/news")
  .then(res => res.json())
  .then(data => {
    const container = document.getElementById("news-container");

    data.forEach(article => {
      const div = document.createElement("div");
      div.className = "card";
      div.innerHTML = `
        <h3>${article.title}</h3>
        <p>${article.description || ""}</p>
        <a href="${article.url}" target="_blank">Read more</a>
      `;
      container.appendChild(div);
    });
  })
  .catch(err => console.error(err));

