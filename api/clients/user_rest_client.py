from api.api_request import ApiRequest
from api.base_api import BaseApi
from api.models.generated.person_dto import PersonDto
from api.models.generated.user_dto import User


class UserRestClient(BaseApi):
    BASE = "user"

    # Получить список всех пользователей
    def get_users(self) -> list[PersonDto]:
        uri = ApiRequest(
            endpoint=self.BASE + "s"
        )
        return self.send_get_list(uri, PersonDto)

    # Создать пользователя
    def create_user(self, data: User) -> User:
        uri = ApiRequest(
            endpoint=self.BASE,
            body=data
        )
        return self.send_post(uri, User)

    # Удалить пользователя по id
    def delete_user(self, user_id: str):
        uri = ApiRequest(
            endpoint=self.BASE,
            path_segment=user_id
        )
        self.send_delete(uri)
