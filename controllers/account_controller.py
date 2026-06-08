from services.transfer_service import TransferService
from services.admin_service import AdminService

class AccountController:

    @staticmethod
    def transfer(payload):

        origin = payload.get("desde")
        destiny = payload.get("hacia")
        amount = payload.get("monto")

        return TransferService.transfer(
            origin,
            destiny,
            amount
        )

    @staticmethod
    def change_status(payload):

        account_id = payload.get("id")
        new_status = payload.get("status")

        return AdminService.change_status(
            account_id,
            new_status
        )