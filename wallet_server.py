from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import json

from controladores.controlador_cuentas import (
    detalle_cuenta,
    transferencia,
    cambio_estado
)

class PaymentGatewayAPI(BaseHTTPRequestHandler):

    def _response(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):

        url = urlparse(self.path)

        if url.path == "/api/v1/accounts/detail":

            cuenta = parse_qs(url.query).get("id", [None])[0]

            respuesta, codigo = detalle_cuenta(cuenta)

            self._response(respuesta, codigo)

    def do_POST(self):

        content_length = int(
            self.headers.get("Content-Length", 0)
        )

        body = self.rfile.read(content_length)

        payload = json.loads(body.decode())

        if self.path == "/api/v1/transactions/transfer":

            respuesta, codigo = transferencia(payload)

            self._response(respuesta, codigo)

        elif self.path == "/api/v1/accounts/admin/bypass-status":

            respuesta, codigo = cambio_estado(
                payload,
                self.headers
            )

            self._response(respuesta, codigo)


def run():
    server = HTTPServer(("", 8500), PaymentGatewayAPI)
    server.serve_forever()


if __name__ == "__main__":
    run()


    