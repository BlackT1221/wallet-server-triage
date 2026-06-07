import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse

# Importamos nuestros módulos (el bibliotecario y el cerebro)
from repositories import account_repository
from services import transaction_service

class PaymentGatewayAPI(BaseHTTPRequestHandler):

    def _response(self, data, status=200):
        """Método auxiliar para enviar la respuesta HTTP estructurada"""
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def do_GET(self):
        url_parsed = urlparse(self.path)
        path = url_parsed.path
        query = parse_qs(url_parsed.query)

        if path == "/api/v1/accounts/detail":
            if "id" not in query:
                return self._response({"error": "Falta el parámetro 'id'"}, 400)
            
            account_id = query.get("id")[0] 
            account_data = account_repository.get_account(account_id)

            if account_data:
                return self._response(account_data)
            else:
                return self._response({"error": "Cuenta no encontrada"}, 404)
        else:
            return self._response({"msg": "SecureWallet API Gateway Ready"}, 200)

    def do_POST(self):
        url_parsed = urlparse(self.path)
        path = url_parsed.path

        # Leer el body (el JSON que nos envían)
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        try:
            payload = json.loads(body.decode("utf-8"))
        except Exception:
            return self._response({"error": "JSON malformado o inválido"}, 400)


#Transferencias (Delegamos al Cerebro)

        if path == "/api/v1/transactions/transfer":
            origin = payload.get("desde")
            destiny = payload.get("hacia")
            amount = payload.get("monto") 

            # Verificamos que vengan todos los datos
            if not origin or not destiny or amount is None:
                return self._response({"error": "Faltan datos en la petición"}, 400)

            # Llamamos al servicio (Clean Architecture)
            result = transaction_service.process_transfer(origin, destiny, amount)
            
            # Respondemos según lo que nos dijo el servicio
            if result["success"]:
                return self._response({"status": "SUCCESS", "message": result["message"]}, result["status"])
            else:
                return self._response({"error": result["error"]}, result["status"])


        # Endpoint Administrativo 
  
        elif path == "/api/v1/accounts/admin/bypass-status":
            # Solución al Fallo #5: Middleware de seguridad básico
            auth_header = self.headers.get("Authorization")
            
            # Si no mandan este token exacto, ¡Rechazados!
            if auth_header != "Bearer TOKEN_SECRETO_ADSO_2026":
                return self._response({"error": "Acceso denegado. Token inválido o ausente."}, 401)

            acc_id = payload.get("id")
            new_status = payload.get("status")
            
            db = account_repository.load_db()
            
            if acc_id in db:
                db[acc_id]["estado"] = new_status
                account_repository.save_db(db)
                return self._response({"status": "CHANGED", "message": f"Estado de {acc_id} actualizado a {new_status}"})
            
            return self._response({"error": "Cuenta no encontrada"}, 404)

        # Si mandan una ruta que no existe
        return self._response({"error": "Endpoint inválido"}, 404)