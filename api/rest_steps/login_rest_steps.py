import allure

from api.clients.login_rest_client import LoginRestClient
from api.models.generated.login.login_request_json_dto import LoginRequestJson


class LoginRestSteps:

    def __init__(self):
        self.login_client = LoginRestClient()

    @allure.step("Получение токена и авторизация")
    def login_and_update_token(self, login_data: LoginRequestJson):
        response = self.login_client.login_req_json(login_data)
        token = response.access_token
        if self.login_client.shared_session:
            self.login_client.shared_session.headers.update({
                "Authorization": f"Bearer {token}"
            })
