from servicios.servicio_cuentas import (
    consultar_cuenta,
    transferir,
    cambiar_estado
)

from middleware.autenticacion import validar_token


def detalle_cuenta(cuenta_id):

    resultado = consultar_cuenta(cuenta_id)

    if resultado is None:
        return {"error": "Not Found"}, 404

    return resultado, 200


def transferencia(payload):

    return transferir(
        payload.get("desde"),
        payload.get("hacia"),
        payload.get("monto")
    )


def cambio_estado(payload, headers):

    if not validar_token(headers):
        return {"error": "Unauthorized"}, 401

    return cambiar_estado(
        payload.get("id"),
        payload.get("status")
    )

