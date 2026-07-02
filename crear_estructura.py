from pathlib import Path
import shutil

BASE_DIR = Path(".")

# -------------------------
# Carpetas
# -------------------------

directories = [

    "app",

    "app/core",
    "app/routers",

    "app/templates",
    "app/templates/components",

    "app/static",
    "app/static/css",
    "app/static/js",
    "app/static/img",
    "app/static/videos",
    "app/static/icons",

    "app/static/img/hero",
    "app/static/img/footballia",
    "app/static/img/cacao",
    "app/static/img/luxe99",
    "app/static/img/petroglifos",

    "app/data",

    "docs",

    "tools"

]

# -------------------------
# Archivos
# -------------------------

files = [

    "app/__init__.py",

    "app/main.py",

    "app/core/__init__.py",
    "app/core/config.py",

    "app/routers/__init__.py",
    "app/routers/home.py",

    "app/templates/base.html",
    "app/templates/index.html",

    "app/templates/components/navbar.html",
    "app/templates/components/hero.html",
    "app/templates/components/about.html",
    "app/templates/components/projects.html",
    "app/templates/components/technologies.html",
    "app/templates/components/contact.html",
    "app/templates/components/footer.html",

    "app/static/css/base.css",
    "app/static/css/navbar.css",
    "app/static/css/hero.css",
    "app/static/css/about.css",
    "app/static/css/projects.css",
    "app/static/css/technologies.css",
    "app/static/css/contact.css",
    "app/static/css/footer.css",

    "app/static/js/app.js",
    "app/static/js/animations.js",

    "app/data/profile.json",
    "app/data/projects.json",

    "docs/Sprint01.md",

    "tools/git_push.bat",

    "requirements.txt",
    "render.yaml",
    "README.md",
    ".gitignore",
    ".env"

]

# -------------------------
# Eliminar archivos viejos
# -------------------------

old_files = [

    "app/routes.py",
    "app/config.py",
    "comprimir_proyecto.py"

]

for file in old_files:

    path = BASE_DIR / file

    if path.exists():

        path.unlink()

        print(f"Eliminado: {file}")

# -------------------------
# Crear carpetas
# -------------------------

for directory in directories:

    (BASE_DIR / directory).mkdir(parents=True, exist_ok=True)

# -------------------------
# Crear archivos
# -------------------------

for file in files:

    path = BASE_DIR / file

    path.touch(exist_ok=True)

print("\nProyecto reorganizado correctamente.")