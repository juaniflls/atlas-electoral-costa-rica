"""Prepara la distribución pública del Atlas a partir del HTML generado."""
from argparse import ArgumentParser
from io import BytesIO
from pathlib import Path
import re
import shutil
import unicodedata
from zipfile import ZIP_DEFLATED, ZipFile

from openpyxl import load_workbook

SOURCE_URL = "salidas/Atlas_Bases_Electorales_Originales.zip"
PUBLIC_URL = "salidas/Atlas_Bases_Electorales_Publicas.zip"
PUBLIC_ZIP = Path("publicacion/Atlas_Bases_Electorales_Publicas.zip")
SOURCE_BOOKS = (
    "Base_Electoral_Diputaciones_1953-2026.xlsx",
    "Base_Electoral_Presidencial_1953-2026.xlsx",
    "Base_Final_Candidaturas_Diputaciones_1953-2026.xlsx",
    "Base_Final_Candidaturas_Presidenciales_1953-2026.xlsx",
    "Base_Final_Diputaciones_Electas_1953-2026.xlsx",
    "Base_Final_Diseno_Papeletas_Diputaciones_1953-2026.xlsx",
    "Base_Final_Diseno_Papeletas_Presidenciales_1953-2026.xlsx",
    "Base_Final_Partidos_Politicos_1953-2026.xlsx",
    "Base_partidos_cancelados.xlsx",
)
IDENTIFIERS = re.compile(r"\b(?:cedulas?|dni|documento de identidad|identificacion personal)\b")


def normalized(value):
    ascii_value = unicodedata.normalize("NFKD", str(value)).encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", ascii_value.lower()).split())


def identifier_columns(sheet):
    for row in sheet.iter_rows(min_row=1, max_row=4, values_only=True):
        for index, value in enumerate(row, 1):
            if isinstance(value, str) and len(value) < 80 and IDENTIFIERS.search(normalized(value)):
                yield index


def check_public_zip(path):
    with ZipFile(path) as archive:
        if archive.testzip() or sorted(archive.namelist()) != sorted(SOURCE_BOOKS):
            raise ValueError(f"ZIP público inválido: {path}")
        for name in SOURCE_BOOKS:
            book = load_workbook(BytesIO(archive.read(name)), read_only=True)
            try:
                for sheet in book.worksheets:
                    if set(identifier_columns(sheet)):
                        raise ValueError(f"Campo de identificación personal en {name} / {sheet.title}")
            finally:
                book.close()


def build_public_zip(root):
    source = root / SOURCE_URL
    target = root / PUBLIC_ZIP
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".tmp")
    try:
        with ZipFile(source) as original, ZipFile(temporary, "w", ZIP_DEFLATED) as public:
            member_index = {}
            for member in original.namelist():
                name = Path(member).name
                if name in SOURCE_BOOKS:
                    if name in member_index:
                        raise ValueError(f"Dos copias de {name} en el ZIP de trabajo")
                    member_index[name] = member
            if set(member_index) != set(SOURCE_BOOKS):
                raise ValueError("El ZIP de trabajo debe contener los nueve libros esperados")
            for name in SOURCE_BOOKS:
                content = original.read(member_index[name])
                read_only = load_workbook(BytesIO(content), read_only=True)
                try:
                    changes = {sheet.title: set(identifier_columns(sheet)) for sheet in read_only.worksheets}
                finally:
                    read_only.close()
                if any(changes.values()):
                    book = load_workbook(BytesIO(content))
                    try:
                        for sheet_name, columns in changes.items():
                            sheet = book[sheet_name]
                            for index in sorted(columns, reverse=True):
                                sheet.delete_cols(index)
                            if columns:
                                print(f"Campos de identificación retirados: {name} / {sheet_name} ({len(columns)})")
                        buffer = BytesIO()
                        book.save(buffer)
                        content = buffer.getvalue()
                    finally:
                        book.close()
                public.writestr(name, content)
        check_public_zip(temporary)
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)
    return target


def stage_site(root, destination):
    source = root / "index.html"
    size = source.stat().st_size
    if size < 100_000 or size >= 100 * 1024**2:
        raise ValueError(f"index.html no es un HTML completo dentro del límite de Git: {size} bytes")
    page = source.read_text(encoding="utf-8")
    if not all(marker in page for marker in ('id="atlas-data"', 'id="atlas-console-assets"', SOURCE_URL)):
        raise ValueError("index.html no contiene los componentes esperados del generador")
    if destination.exists() and any(destination.iterdir()):
        raise ValueError(f"El destino debe ser una carpeta nueva o vacía: {destination}")
    public_zip = root / PUBLIC_ZIP
    check_public_zip(public_zip)
    destination.mkdir(parents=True, exist_ok=True)
    updated = page.replace(SOURCE_URL, PUBLIC_URL)
    updated = updated.replace('download="Atlas_Bases_Electorales_Originales.zip"',
                              'download="Atlas_Bases_Electorales_Publicas.zip"')
    updated = updated.replace("Nueve archivos Excel incluidos en el paquete del proyecto.",
                              "Nueve hojas de trabajo derivadas de las bases del Atlas para consulta pública.")
    updated = updated.replace("Descargar nueve bases Excel (ZIP)", "Descargar nueve bases públicas (ZIP)")
    (destination / "index.html").write_text(updated, encoding="utf-8")
    download = destination / PUBLIC_URL
    download.parent.mkdir()
    shutil.copyfile(public_zip, download)
    (destination / ".nojekyll").touch()
    print(f"Pages preparado: {destination} · HTML {size:,} bytes")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preparar-bases", action="store_true")
    parser.add_argument("--salida", type=Path)
    args = parser.parse_args()
    if not args.preparar_bases and args.salida is None:
        parser.error("indique --preparar-bases, --salida o ambas opciones")
    root = Path(__file__).resolve().parents[1]
    if args.preparar_bases:
        print(build_public_zip(root))
    if args.salida is not None:
        stage_site(root, args.salida)


if __name__ == "__main__":
    main()
