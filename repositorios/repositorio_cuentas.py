import json

DATA_FILE = "accounts.json"


def obtener_cuentas():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def guardar_cuentas(datos):
    with open(DATA_FILE, "w") as f:
        json.dump(datos, f, indent=4)

        