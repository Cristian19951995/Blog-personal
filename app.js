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

function filtrarContenido() {
  const input = document.getElementById("search-input");
  if (!input) return;
  const q = input.value.toLowerCase().trim();
  document.querySelectorAll(".searchable-item").forEach(item => {
    item.style.display = item.innerText.toLowerCase().includes(q) ? "block" : "none";
  });
}

function filtrarCategoria(cat, boton) {
  document.querySelectorAll(".filter-btn").forEach(b => b.classList.remove("active"));
  boton.classList.add("active");
  document.querySelectorAll(".searchable-item").forEach(item => {
    item.style.display =
      cat === "todos" || item.dataset.category === cat ? "block" : "none";
  });
}

function agregarComentario(e) {
  e.preventDefault();
  const autor = document.getElementById("comment-author").value.trim() || "Visitante";
  const texto = document.getElementById("comment-text").value.trim();
  if (!texto) return;

  const lista = JSON.parse(localStorage.getItem("blog-comments") || "[]");
  lista.unshift({ autor, texto, fecha: new Date().toLocaleDateString("es-ES") });
  localStorage.setItem("blog-comments", JSON.stringify(lista));

  document.getElementById("comment-text").value = "";
  cargarComentarios();
}

function cargarComentarios() {
  const box = document.getElementById("comments-list");
  if (!box) return;
  const lista = JSON.parse(localStorage.getItem("blog-comments") || "[]");
  box.innerHTML = lista.length
    ? lista.map(c => `<div style="border-top:1px solid var(--border);padding:0.75rem 0;"><strong>${c.autor}</strong> <small style="color:var(--muted)">· ${c.fecha}</small><p style="margin-top:0.3rem">${c.texto}</p></div>`).join("")
    : "<p style='color:var(--muted)'>Aún no hay comentarios. ¡Escribe el primero!</p>";
}
