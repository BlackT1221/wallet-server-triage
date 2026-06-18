from repositories.account_repository import AccountRepository

class AdminService:

    @staticmethod
    def change_status(account_id, new_status):

        db = AccountRepository.get_all()

        if account_id not in db:
            return {"error": "Cuenta no encontrada"}, 404

        valid_states = ["ACTIVA", "BLOQUEADA"]

        if new_status not in valid_states:
            return {"error": "Estado invalido"}, 422

        db[account_id]["estado"] = new_status

        AccountRepository.save(db)

        return {
            "status": "SUCCESS",
            "message": "Estado actualizado"
        }, 200