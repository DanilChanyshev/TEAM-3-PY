from typing import TypeVar

import requests
from pydantic import BaseModel

from api.api_request import ApiRequest
from config.settings import settings

DEFAULT_TIMEOUT = 15
DEFAULT_HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json",
}


T = TypeVar("T", bound=BaseModel)


class BaseApi:
    shared_session = None

    def __init__(self):
        self.base_url = settings.API_BASE_URL
        if BaseApi.shared_session is None:
            raise RecursionError("pi session is not initialized")

    @classmethod
    def set_session(cls, session):
        BaseApi.shared_session = session

    # Отправить GET запрос
    def send_get(self, request: ApiRequest, response_dto: type[T]) -> T:
        return self._send_request("GET", request, response_dto)

    # Отправить GET запрос (возврат list)
    def send_get_list(self, request: ApiRequest, response_dto: type[T]) -> list[T]:
        return self._send_request_list("GET", request, response_dto)

    # Отправить POST запрос
    def send_post(self, request: ApiRequest, response_dto: type[T]) -> T:
        return self._send_request("POST", request, response_dto)

    # Отправить PUT запрос
    def send_put(self, request: ApiRequest, response_dto: type[T]) -> T:
        return self._send_request("PUT", request, response_dto)

    # Отправить DELETE запрос
    def send_delete(self, request: ApiRequest) -> None:
        self._send_emtpy("DELETE", request)

    # Отправить rest запрос с ожидания ответа с body
    def _send_request(
            self,
            method: str,
            request: ApiRequest,
            response_dto: type[T]
    ) -> T:

        response = self._execute_request(method, request)
        response.raise_for_status()
        return response_dto.model_validate(response.json())

    # Отправить rest запрос с ожиданиям ответа с body list[]
    def _send_request_list(
            self,
            method: str,
            request: ApiRequest,
            response_dto: type[T]
    ) -> list[T]:

        response = self._execute_request(method, request)
        response.raise_for_status()
        result = response.json()
        return [response_dto.model_validate(item) for item in result]

    # Отправить rest запрос без ожидания ответа с body
    def _send_emtpy(
            self,
            method: str,
            request: ApiRequest
    ) -> None:

        response = self._execute_request(method, request)
        response.raise_for_status()

    # Выпронить rest запрос
    def _execute_request(
            self,
            method: str,
            request: ApiRequest,
    ) -> requests.Response:

        request.body = self._serialize_body(request.body)
        return self.shared_session.request(
            method=method,
            url=self._build_url(request),
            headers=DEFAULT_HEADERS,
            json=request.body,
            timeout=DEFAULT_TIMEOUT
        )

    # Собрать конечный endpoint
    def _build_url(self, request: ApiRequest) -> str:
        url = f"{self.base_url}/{request.endpoint}"
        if request.path_segment is not None:
            url += f"/{request.path_segment}"
        return url

    # Сериализация объекта в json формат
    @staticmethod
    def _serialize_body(body: BaseModel | None) -> dict | None:
        if isinstance(body, BaseModel):
            return body.model_dump(mode="json")
        return body
