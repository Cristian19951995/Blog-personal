from pathlib import Path

# 1. CSS optimizado para teléfonos (menú compacto y legible)
CSS = """
:root {
  --bg: #0f172a;
  --surface: #1e293b;
  --surface-alt: #020617;
  --text: #f1f5f9;
  --muted: #94a3b8;
  --accent: #38bdf8;
  --accent-hover: #7dd3fc;
  --border: #334155;
  --code-bg: #020617;
  --tip-bg: rgba(16, 185, 129, 0.12);
  --tip-border: #10b981;
}
body.light-mode {
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-alt: #f1f5f9;
  --text: #0f172a;
  --muted: #475569;
  --accent: #0284c7;
  --accent-hover: #0369a1;
  --border: #cbd5e1;
  --code-bg: #1e293b;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: system-ui, -apple-system, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.65;
  font-size: 16px;
}
nav {
  background: var(--surface);
  border-bottom: 1px solid var(--border);
  padding: 0.75rem 1rem;
}
.nav-container {
  max-width: 920px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
}
.nav-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.logo {
  font-weight: 800;
  font-size: 1.2rem;
  color: var(--accent);
  text-decoration: none;
}
.nav-links {
  display: flex;
  gap: 0.6rem;
  list-style: none;
  overflow-x: auto;
  padding-bottom: 0.25rem;
  -webkit-overflow-scrolling: touch;
}
.nav-links a {
  color: var(--muted);
  text-decoration: none;
  font-weight: 600;
  font-size: 0.9rem;
  white-space: nowrap;
  padding: 0.3rem 0.6rem;
  border-radius: 6px;
  background: var(--surface-alt);
}
.nav-links a.active, .nav-links a:hover {
  color: #0f172a;
  background: var(--accent);
}
.theme-btn {
  background: var(--surface-alt);
  border: 1px solid var(--border);
  color: var(--text);
  padding: 0.35rem 0.7rem;
  border-radius: 8px;
  cursor: pointer;
  font-size: 0.85rem;
}
.container { max-width: 920px; margin: 0 auto; padding: 1.5rem 1rem; }
header.hero { margin-bottom: 1.75rem; padding-bottom: 1.25rem; border-bottom: 1px solid var(--border); }
header.hero h1 { font-size: 1.75rem; line-height: 1.25; margin-bottom: 0.5rem; }
header.hero p { color: var(--muted); font-size: 1rem; }
.search-input {
  width: 100%;
  padding: 0.75rem 1rem;
  border-radius: 10px;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  font-size: 1rem;
  margin-bottom: 1.25rem;
}
.filter-group { display: flex; gap: 0.45rem; margin-bottom: 1.5rem; flex-wrap: wrap; }
.filter-btn {
  background: var(--surface);
  border: 1px solid var(--border);
  color: var(--muted);
  padding: 0.35rem 0.8rem;
  border-radius: 999px;
  cursor: pointer;
  font-size: 0.85rem;
}
.filter-btn.active { background: var(--accent); color: #0f172a; border-color: var(--accent); font-weight: 700; }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(270px, 1fr)); gap: 1rem; }
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 1.25rem;
  margin-bottom: 1.25rem;
}
.card h2 { font-size: 1.3rem; margin-bottom: 0.5rem; }
.card h3 { font-size: 1.1rem; margin: 1rem 0 0.4rem; color: var(--accent); }
.card p { color: var(--muted); margin-bottom: 0.85rem; }
.meta { display: block; font-size: 0.82rem; color: var(--accent); margin-bottom: 0.35rem; font-weight: 600; }
.tag {
  display: inline-block;
  background: rgba(56, 189, 248, 0.15);
  color: var(--accent);
  font-size: 0.78rem;
  padding: 0.18rem 0.55rem;
  border-radius: 999px;
  margin: 0 0.3rem 0.3rem 0;
}
.btn {
  display: inline-block;
  background: var(--accent);
  color: #0f172a;
  font-weight: 700;
  text-decoration: none;
  padding: 0.55rem 1rem;
  border-radius: 8px;
  font-size: 0.9rem;
  border: none;
  cursor: pointer;
}
.callout {
  padding: 0.9rem 1rem;
  border-radius: 8px;
  margin: 1rem 0;
  border-left: 4px solid var(--tip-border);
  background: var(--tip-bg);
}
.code-wrapper {
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 10px;
  margin: 1rem 0;
  overflow: hidden;
}
.code-header {
  background: #1e293b;
  padding: 0.45rem 0.85rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.82rem;
  color: #cbd5e1;
}
.copy-btn {
  background: transparent;
  border: 1px solid #475569;
  color: #f8fafc;
  padding: 0.25rem 0.6rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.78rem;
}
pre {
  padding: 0.9rem;
  overflow-x: auto;
  font-family: monospace;
  font-size: 0.86rem;
  line-height: 1.5;
  color: #e2e8f0;
}
table { width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.9rem; }
th, td { border: 1px solid var(--border); padding: 0.6rem; text-align: left; }
th { background: var(--surface-alt); color: var(--accent); }
ul.styled-list { margin-left: 1.25rem; color: var(--muted); margin-bottom: 1rem; }
footer {
  border-top: 1px solid var(--border);
  text-align: center;
  padding: 1.5rem 1rem;
  color: var(--muted);
  font-size: 0.85rem;
  margin-top: 2rem;
}
"""

# 2. JavaScript unificado (Tema, Copiar código, Buscador, Filtros, Comentarios)
JS = """
document.addEventListener("DOMContentLoaded", () => {
  if (localStorage.getItem("blog-theme") === "light") {
    document.body.classList.add("light-mode");
  }
  actualizarBotonTema();
  cargarComentarios();
});

function toggleTheme() {
  document.body.classList.toggle("light-mode");
  localStorage.setItem("blog-theme", document.body.classList.contains("light-mode") ? "light" : "dark");
  actualizarBotonTema();
}

function actualizarBotonTema() {
  const btn = document.getElementById("theme-toggle");
  if (btn) btn.textContent = document.body.classList.contains("light-mode") ? "🌙 Oscuro" : "☀️ Claro";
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
    item.style.display = (cat === "todos" || item.dataset.category === cat) ? "block" : "none";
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
"""

def envolver_pagina(titulo: str, activo: str, cuerpo: str) -> str:
    enlaces = [
        ("index.html", "Inicio"),
        ("articulo.html", "Artículo"),
        ("python.html", "Python"),
        ("til.html", "Notas TIL"),
        ("recursos.html", "Recursos"),
        ("proyectos.html", "Proyectos"),
        ("sobre-mi.html", "Sobre mí"),
    ]
    menu_html = "\n          ".join(
        f'<li><a href="{href}" class="{"active" if href == activo else ""}">{nombre}</a></li>'
        for href, nombre in enlaces
    )
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{titulo} | DevBlog.py</title>
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <nav>
    <div class="nav-container">
      <div class="nav-top">
        <a href="index.html" class="logo">DevBlog.py</a>
        <button id="theme-toggle" class="theme-btn" onclick="toggleTheme()">☀️ Claro</button>
      </div>
      <ul class="nav-links">
        {menu_html}
      </ul>
    </div>
  </nav>
  <div class="container">
    {cuerpo}
  </div>
  <footer>
    <p>© 2026 Mi Blog Personal · Construido con Python en GitHub Pages</p>
  </footer>
  <script src="app.js"></script>
</body>
</html>"""

PAGINAS = {
    "index.html": ("Inicio", """
    <header class="hero">
      <h1>Blog Técnico, Python y Automatización</h1>
      <p>Bitácora personal creada y mantenida desde el teléfono con Python y GitHub Pages.</p>
    </header>
    <input type="text" id="search-input" class="search-input" onkeyup="filtrarContenido()" placeholder="Buscar artículos (Python, SQLite, Git, API)..." />
    <div class="filter-group">
      <button class="filter-btn active" onclick="filtrarCategoria('todos', this)">Todos</button>
      <button class="filter-btn" onclick="filtrarCategoria('python', this)">Python</button>
      <button class="filter-btn" onclick="filtrarCategoria('datos', this)">Datos</button>
      <button class="filter-btn" onclick="filtrarCategoria('git', this)">Git & Móvil</button>
    </div>
    <article class="card searchable-item" data-category="python">
      <span class="meta">Guía Completa · Python 3.12</span>
