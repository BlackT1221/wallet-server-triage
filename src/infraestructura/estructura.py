class SecurityMiddleware:
    @staticmethod
    def is_authorized(headers) -> bool:
        admin_token = headers.get("SecureWalletAdminToken")
        return admin_token == "SecureWallet2026"
