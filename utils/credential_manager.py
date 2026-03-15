import keyring


class CredentialManager:

    SERVICE_NAME = "TestLogin"

    @staticmethod
    def get_username():

        return keyring.get_password(
            CredentialManager.SERVICE_NAME,
            "username"
        )

    @staticmethod
    def get_password():

        return keyring.get_password(
            CredentialManager.SERVICE_NAME,
            "password"
        )