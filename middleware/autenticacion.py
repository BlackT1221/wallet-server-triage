TOKEN_ADMIN = "SECUREWALLET2026"


def validar_token(headers):
    token = headers.get("X-API-KEY")

    if token != TOKEN_ADMIN:
        return False

    return True


