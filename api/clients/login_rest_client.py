from api.api_request import ApiRequest
from api.base_api import BaseApi
from api.models.generated.login.login_request_json_dto import LoginRequestJson
from api.models.generated.login.login_response_dto import LoginResponse


class LoginRestClient(BaseApi):
    BASE_URL = "login"

    # Получение токена
    def login_req_json(self, login_data: LoginRequestJson):

        uri = ApiRequest(
            endpoint=self.BASE_URL,
            body=login_data
        )

        return self.send_post(uri, LoginResponse)
