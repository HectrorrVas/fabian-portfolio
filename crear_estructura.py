from pathlib import Path

# ==========================================
# Proyecto: Portfolio Profesional
# ==========================================

BASE_DIR = Path(".")

# Directorios
directories = [
    "app",

    "app/templates",
    "app/templates/components",

    "app/static",

    "app/static/css",
    "app/static/js",
    "app/static/img",

    "app/static/img/hero",
    "app/static/img/footballia",
    "app/static/img/cacao",
    "app/static/img/luxe99",
    "app/static/img/petroglifos",

    "app/data",
]

# Archivos
files = [

    # Python
    "app/main.py",
    "app/routes.py",
    "app/config.py",
    "app/__init__.py",

    # Templates
    "app/templates/base.html",
    "app/templates/index.html",

    # Componentes
    "app/templates/components/navbar.html",
    "app/templates/components/hero.html",
    "app/templates/components/about.html",
    "app/templates/components/projects.html",
    "app/templates/components/technologies.html",
    "app/templates/components/contact.html",
    "app/templates/components/footer.html",

    # CSS
    "app/static/css/base.css",
    "app/static/css/navbar.css",
    "app/static/css/hero.css",
    "app/static/css/about.css",
    "app/static/css/projects.css",
    "app/static/css/technologies.css",
    "app/static/css/contact.css",
    "app/static/css/footer.css",

    # JavaScript
    "app/static/js/app.js",
    "app/static/js/animations.js",

    # Datos
    "app/data/projects.json",

    # Raíz
    "requirements.txt",
    "render.yaml",
    "README.md",
    ".gitignore",
]

# Crear carpetas
for directory in directories:
    path = BASE_DIR / directory
    path.mkdir(parents=True, exist_ok=True)

# Crear archivos
for file in files:
    path = BASE_DIR / file
    path.touch(exist_ok=True)

print("✅ Estructura del proyecto creada correctamente.")