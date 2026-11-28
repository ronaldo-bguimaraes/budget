from pathlib import Path
from zipfile import ZipFile


faturas = Path(__file__).joinpath("../faturas").resolve()


def get_csv(zip_path: str, password: str):
    password_bytes = password.encode("utf-8")
    with ZipFile(zip_path, "r") as zf:
        namelist = zf.namelist()
        if len(namelist) > 1:
            raise Exception("Caralho bixo tem mais")
        filename = namelist[0]
        with zf.open(filename, pwd=password_bytes) as file:
            content = file.read().decode("utf-8")
            return content


for path in faturas.iterdir():
    get_csv(path, "059420")
