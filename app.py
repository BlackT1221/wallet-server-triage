import json

from http.server import BaseHTTPRequestHandler, HTTPServer

from controllers.account_controller import AccountController
from middlewares.auth_middleware import validate_admin


class SecureWalletAPI(BaseHTTPRequestHandler):

    def response(self, data, status=200):

        self.send_response(status)
        self.send_header(
            "Content-Type",
            "application/json"
        )
        self.end_headers()

        self.wfile.write(
            json.dumps(data).encode("utf-8")
        )

    def do_POST(self):

        content_length = int(
            self.headers.get(
                "Content-Length",
                0
            )
        )

        body = self.rfile.read(content_length)

        try:
            payload = json.loads(
                body.decode("utf-8")
            )

            # Diagnóstico temporal
            print("RUTA RECIBIDA:", self.path)

        except Exception:
            return self.response(
                {"error": "Bad Request"},
                400
            )

        # Transferencias
        if self.path == "/api/v1/transactions/transfer":

            result, status = (
                AccountController.transfer(
                    payload
                )
            )

            return self.response(
                result,
                status
            )

        # Endpoint administrativo protegido
        if self.path == "/api/v1/accounts/admin/bypass-status":

            if not validate_admin(self.headers):

                return self.response(
                    {"error": "Unauthorized"},
                    401
                )

            result, status = (
                AccountController.change_status(
                    payload
                )
            )

            return self.response(
                result,
                status
            )

        return self.response(
            {"error": "Endpoint invalido"},
            404
        )


def run():

    server = HTTPServer(
        ("", 8500),
        SecureWalletAPI
    )

    print(
        "SecureWallet API ejecutándose en puerto 8500"
    )

    server.serve_forever()


if __name__ == "__main__":
    run()