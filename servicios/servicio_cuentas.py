from repositorios.repositorio_cuentas import (
    obtener_cuentas,
    guardar_cuentas
)

import threading

lock = threading.Lock()


def consultar_cuenta(cuenta_id):

    db = obtener_cuentas()

    if cuenta_id not in db:
        return None

    return db[cuenta_id]


def transferir(desde, hacia, monto):

    with lock:

        db = obtener_cuentas()

        if desde not in db:
            return {"error": "Cuenta origen no encontrada"}, 404

        if hacia not in db:
            return {"error": "Cuenta destino no encontrada"}, 404

        if not isinstance(monto, (int, float)):
            return {"error": "Monto inválido"}, 400

        if monto <= 0:
            return {"error": "Monto inválido"}, 400

        if db[desde]["estado"] != "ACTIVA":
            return {"error": "Cuenta origen bloqueada"}, 403

        if db[hacia]["estado"] != "ACTIVA":
            return {"error": "Cuenta destino bloqueada"}, 403

        if db[desde]["saldo"] < monto:
            return {"error": "Fondos insuficientes"}, 400

        db[desde]["saldo"] -= monto
        db[hacia]["saldo"] += monto

        db[desde]["historial"].append({
            "tipo": "DEBITO",
            "monto": monto,
            "target": hacia
        })

        db[hacia]["historial"].append({
            "tipo": "CREDITO",
            "monto": monto,
            "target": desde
        })

        guardar_cuentas(db)

        return {
            "status": "SUCCESS",
            "message": "Transferencia procesada"
        }, 200


def cambiar_estado(cuenta, estado):

    db = obtener_cuentas()

    if cuenta not in db:
        return {"error": "Not Found"}, 404

    db[cuenta]["estado"] = estado

    guardar_cuentas(db)

    return {"status": "CHANGED"}, 200

