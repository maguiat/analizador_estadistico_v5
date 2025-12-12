document.addEventListener("DOMContentLoaded", () => {
  const input = document.getElementById("searchInput");
  const resultsBox = document.getElementById("searchResults");

  if (!input || !resultsBox) return;

  let timeout = null;

  input.addEventListener("input", () => {
    const q = input.value.trim();

    clearTimeout(timeout);

    if (q.length < 2) {
      resultsBox.style.display = "none";
      resultsBox.innerHTML = "";
      return;
    }

    timeout = setTimeout(() => {
      fetch(`/buscar_api?q=${encodeURIComponent(q)}`)
        .then(res => res.json())
        .then(data => {
          resultsBox.innerHTML = "";

          if (!data.length) {
            resultsBox.style.display = "none";
            return;
          }

          data.forEach(r => {
            const a = document.createElement("a");
            a.href = `/${r.unidad}`;
            a.className = "list-group-item list-group-item-action small";
            const regex = new RegExp(`(${q})`, "gi");
            const fragmentoResaltado = r.fragmento.replace(
            regex,
            "<strong>$1</strong>"
            );

            a.innerHTML = `
            <div class="text-muted">${r.unidad.toUpperCase()}</div>
            <div>… ${fragmentoResaltado} …</div>
            `;

            resultsBox.appendChild(a);
          });

          resultsBox.style.display = "block";
        });
    }, 300); // debounce
  });

  document.addEventListener("click", () => {
    resultsBox.style.display = "none";
  });
});
