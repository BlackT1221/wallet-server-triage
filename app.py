import json

from http.server import BaseHTTPRequestHandler, HTTPServer

from controllers.account_controller import AccountController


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
        except Exception:
            return self.response(
                {"error": "Bad Request"},
                400
            )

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