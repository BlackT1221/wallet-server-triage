from services.transfer_service import TransferService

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