from repositories.account_repository import AccountRepository

class TransferService:

    @staticmethod
    def transfer(origin, destiny, amount):

        db = AccountRepository.get_all()

        if origin not in db or destiny not in db:
            return {"error": "Cuenta no encontrada"}, 404

        if not isinstance(amount, (int, float)):
            return {"error": "Monto invalido"}, 422

        if amount <= 0:
            return {"error": "Monto invalido"}, 422

        if db[origin]["estado"] != "ACTIVA":
            return {"error": "Cuenta origen bloqueada"}, 403

        if db[destiny]["estado"] != "ACTIVA":
            return {"error": "Cuenta destino bloqueada"}, 403

        if db[origin]["saldo"] < amount:
            return {"error": "Fondos insuficientes"}, 400

        db[origin]["saldo"] -= amount
        db[destiny]["saldo"] += amount

        AccountRepository.save(db)

        return {
            "status": "SUCCESS",
            "message": "Transferencia procesada"
        }, 200