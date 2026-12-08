// 1. Persistencia de Modo Claro / Oscuro
document.addEventListener("DOMContentLoaded", () => {
  const savedTheme = localStorage.getItem("blog-theme");
  if (savedTheme === "light") {
    document.body.classList.add("light-mode");
  }
  actualizarTextoBotonTema();
  cargarComentarios();
});

function toggleTheme() {
  document.body.classList.toggle("light-mode");
  const isLight = document.body.classList.contains("light-mode");
  localStorage.setItem("blog-theme", isLight ? "light" : "dark");
  actualizarTextoBotonTema();
}

function actualizarTextoBotonTema() {
  const btn = document.getElementById("theme-toggle");
  if (!btn) return;
  const isLight = document.body.classList.contains("light-mode");
  btn.textContent = isLight ? "🌙 Modo Oscuro" : "☀️ Modo Claro";
}

// 2. Copiar bloques de código
function copiarCodigo(boton) {
  const codigo = boton.parentElement.nextElementSibling.innerText;
  navigator.clipboard.writeText(codigo).then(() => {
    const original = boton.innerText;
    boton.innerText = "¡Copiado!";
    setTimeout(() => { boton.innerText = original; }, 2000);
  });
}

// 3. Buscador en tiempo real
function filtrarContenido() {
  const input = document.getElementById("search-input");
  if (!input) return;
  const query = input.value.toLowerCase().trim();
  const tarjetas = document.querySelectorAll(".searchable-item");

  tarjetas.forEach(card => {
    const texto = card.innerText.toLowerCase();
    card.style.display = texto.includes(query) ? "block" : "none";
  });
}

// 4. Filtro por categoría
function filtrarCategoria(categoria, boton) {
  document.querySelectorAll(".filter-btn").forEach(b => b.classList.remove("active"));
  boton.classList.add("active");

  const tarjetas = document.querySelectorAll(".searchable-item");
  tarjetas.forEach(card => {
    const cat = card.getAttribute("data-category");
    if (categoria === "todos" || cat === categoria) {
      card.style.display = "block";
    } else {
      card.style.display = "none";
    }
  });
}

// 5. Comentarios guardados en el navegador
function agregarComentario(event) {
  event.preventDefault();
  const nombre = document.getElementById("comment-author").value.trim() || "Visitante";
  const texto = document.getElementById("comment-text").value.trim();
  if (!texto) return;

  const comentarios = JSON.parse(localStorage.getItem("blog-comments") || "[]");
  comentarios.unshift({
    autor: nombre,
    texto: texto,
    fecha: new Date().toLocaleDateString("es-ES")
  });
  localStorage.setItem("blog-comments", JSON.stringify(comentarios));

  document.getElementById("comment-text").value = "";
  cargarComentarios();
}

function cargarComentarios() {
  const lista = document.getElementById("comments-list");
  if (!lista) return;
  const comentarios = JSON.parse(localStorage.getItem("blog-comments") || "[]");

  if (comentarios.length === 0) {
    lista.innerHTML = "<p style='color:var(--muted)'>Sé el primero en dejar una nota en este artículo.</p>";
    return;
  }

  lista.innerHTML = comentarios.map(c => `
    <div class="comment-item">
      <strong>${c.autor}</strong> <span style="color:var(--muted); font-size:0.85rem;">· ${c.fecha}</span>
      <p style="margin-top:0.35rem;">${c.texto}</p>
    </div>
  `).join("");
}
