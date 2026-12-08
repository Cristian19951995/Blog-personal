document.addEventListener("DOMContentLoaded", () => {
  if (localStorage.getItem("blog-theme") === "light") {
    document.body.classList.add("light-mode");
  }
  actualizarBotonTema();
  cargarComentarios();
});

function toggleTheme() {
  document.body.classList.toggle("light-mode");
  localStorage.setItem(
    "blog-theme",
    document.body.classList.contains("light-mode") ? "light" : "dark"
  );
  actualizarBotonTema();
}

function actualizarBotonTema() {
  const btn = document.getElementById("theme-toggle");
  if (btn) {
    btn.textContent = document.body.classList.contains("light-mode")
      ? "🌙 Oscuro"
      : "☀️ Claro";
  }
}

function copiarCodigo(boton) {
  const codigo = boton.parentElement.nextElementSibling.innerText;
  navigator.clipboard.writeText(codigo).then(() => {
    const orig = boton.innerText;
    boton.innerText = "¡Copiado!";
    setTimeout(() => { boton.innerText = orig; }, 1800);
  });
}

let categoriaActual = "todos";

function filtrarContenido() {
  const input = document.getElementById("search-input");
  const q = input ? input.value.toLowerCase().trim() : "";

  document.querySelectorAll(".searchable-item").forEach(item => {
    const coincideTexto = item.innerText.toLowerCase().includes(q);
    const coincideCat =
      categoriaActual === "todos" ||
      !item.dataset.category ||
      item.dataset.category === categoriaActual;

    item.style.display = coincideTexto && coincideCat ? "block" : "none";
  });
}

function filtrarCategoria(cat, boton) {
  categoriaActual = cat;
  document.querySelectorAll(".filter-btn").forEach(b => b.classList.remove("active"));
  boton.classList.add("active");
  filtrarContenido();
}

function agregarComentario(e) {
  e.preventDefault();
  const autorInput = document.getElementById("comment-author");
  const textoInput = document.getElementById("comment-text");

  const autor = autorInput.value.trim() || "Visitante";
  const texto = textoInput.value.trim();
  if (!texto) return;

  const lista = JSON.parse(localStorage.getItem("blog-comments") || "[]");
  lista.unshift({ autor, texto, fecha: new Date().toLocaleDateString("es-CO") });
  localStorage.setItem("blog-comments", JSON.stringify(lista));

  textoInput.value = "";
  cargarComentarios();
}

function cargarComentarios() {
  const box = document.getElementById("comments-list");
  if (!box) return;
  const lista = JSON.parse(localStorage.getItem("blog-comments") || "[]");
  box.innerHTML = "";

  if (!lista.length) {
    box.innerHTML = "<p style='color:var(--muted)'>Aún no hay comentarios. ¡Escribe el primero!</p>";
    return;
  }

  lista.forEach(c => {
    const div = document.createElement("div");
    div.style.borderTop = "1px solid var(--border)";
    div.style.padding = "0.75rem 0";

    const strong = document.createElement("strong");
    strong.textContent = c.autor;

    const small = document.createElement("small");
    small.style.color = "var(--muted)";
    small.textContent = ` · ${c.fecha}`;

    const p = document.createElement("p");
    p.style.marginTop = "0.3rem";
    p.textContent = c.texto;

    div.appendChild(strong);
    div.appendChild(small);
    div.appendChild(p);
    box.appendChild(div);
  });
}
