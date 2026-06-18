from http.server import HTTPServer
from controllers.http_handler import PaymentGatewayAPI

def run(port=8500):
    server_address = ('', port)
    httpd = HTTPServer(server_address, PaymentGatewayAPI)
    print(f"Arquitectura Limpia activada.")
    print(f"SecureWallet corriendo en el puerto {port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor apagado.")
        pass
    httpd.server_close()

if __name__ == "__main__":
    run()