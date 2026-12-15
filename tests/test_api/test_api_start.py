
from api.clients.user_rest_client import UserRestClient
from api.dto.enums import sex_enum
from api.dto.generated import user_dto
from api.dto.generated.login.login_request_json_dto import LoginRequestJson
from api.rest_steps.login_rest_steps import LoginRestSteps

user_data = LoginRequestJson(
    username="user@pflb.ru",
    password="user"
)


def test_login():
    client = LoginRestSteps()
    print(client.login_and_update_token(user_data))

def test_api_start():
    p_api = UserRestClient()
    users = p_api.get_users()
    print(users[1])

def test_post_user():
    client = LoginRestSteps()
    client.login_and_update_token(user_data)
    p_api = UserRestClient()
    user = user_dto.User(
        age = 19,
        firstName = "Danil",
        id = 2,
        money = 12.4,
        secondName = "Testers",
        sex = sex_enum.Sex.MALE
    )
    creat = p_api.create_user(user)
    print(creat)

def test_delete_user():
    client = LoginRestSteps()
    client.login_and_update_token(user_data)
    p_api = UserRestClient()
    p_api.delete_user("40567")
