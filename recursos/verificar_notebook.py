"""Comprueba que los libros de consulta reconstruyen el sitio en una copia temporal."""

import shutil
import subprocess
import sys
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import nbformat
from IPython import display
from IPython.core.interactiveshell import InteractiveShell

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = "Atlas_Electoral_Generador.ipynb"
PUBLIC_PACKAGE = Path("publicacion/Atlas_Bases_Electorales_Publicas.zip")
CANDIDATURES = "Base_Final_Candidaturas_Diputaciones_1953-2026.xlsx"


def copy_tracked_files(destination):
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    for name in paths.decode("utf-8").split("\0"):
        if not name:
            continue
        source = ROOT / name
        if not source.is_file():
            raise FileNotFoundError(f"Archivo rastreado ausente en la copia de trabajo: {name}")
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)

    with ZipFile(destination / PUBLIC_PACKAGE) as books:
        with books.open(CANDIDATURES) as source:
            with (destination / CANDIDATURES).open("wb") as target:
                shutil.copyfileobj(source, target)


def execute_notebook(root):
    sys.path.insert(0, str(root))
    notebook = nbformat.read(root / NOTEBOOK, as_version=4)
    shell = InteractiveShell.instance()
    display.display = lambda *args, **kwargs: None
    count = 0
    for index, cell in enumerate(notebook.cells, 1):
        if cell.cell_type != "code":
            continue
        print(f"Celda {index}/{len(notebook.cells)}", flush=True)
        result = shell.run_cell(cell.source, store_history=False)
        result.raise_error()
        count += 1
    return count


def main():
    with TemporaryDirectory(prefix="atlas-verificacion-") as directory:
        root = Path(directory)
        copy_tracked_files(root)
        with chdir(root):
            count = execute_notebook(root)
        subprocess.run(
            [sys.executable, "scripts/preparar_pages.py", "--salida", "_site"],
            cwd=root,
            check=True,
        )
        print(f"Verificación completa: {count} celdas de código y artefacto Pages.")


if __name__ == "__main__":
    main()
