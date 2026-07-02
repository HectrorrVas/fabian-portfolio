from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

# ======================================
# Configuración
# ======================================

PROYECTO = Path(".")
SALIDA = Path("Portafolio.zip")

EXCLUIR_CARPETAS = {
    ".venv",
    ".git",
    "__pycache__",
    ".idea",
    ".vscode",
    ".pytest_cache"
}

EXCLUIR_EXTENSIONES = {
    ".pyc",
    ".pyo",
    ".log"
}

EXCLUIR_ARCHIVOS = {
    "Portafolio.zip"
}

# ======================================

with ZipFile(SALIDA, "w", ZIP_DEFLATED) as zipf:

    for archivo in PROYECTO.rglob("*"):

        # Omitir carpetas excluidas
        if any(parte in EXCLUIR_CARPETAS for parte in archivo.parts):
            continue

        # Omitir extensiones
        if archivo.suffix in EXCLUIR_EXTENSIONES:
            continue

        # Omitir archivo zip anterior
        if archivo.name in EXCLUIR_ARCHIVOS:
            continue

        if archivo.is_file():
            zipf.write(
                archivo,
                archivo.relative_to(PROYECTO)
            )

print(f"\n✅ Proyecto comprimido correctamente en:\n{SALIDA.resolve()}")