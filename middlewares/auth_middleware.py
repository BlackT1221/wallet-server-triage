ADMIN_TOKEN = "SECUREWALLET-2026"

def validate_admin(headers):

    token = headers.get("X-ADMIN-TOKEN")

    return token == ADMIN_TOKEN