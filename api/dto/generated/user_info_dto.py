from decimal import Decimal

from pydantic import BaseModel, Field

from api.dto.enums.sex_enum import Sex
from api.dto.generated.car_dto import Car


class UserInfo(BaseModel):
    age: int | None = Field(None, description='Возраст', examples=[19])
    cars: list[Car] | None = None
    firstName: str | None = Field(None, examples=['Василий'])
    house: int | None = Field(None, examples=[10])
    id: int | None = Field(None, examples=[10])
    money: Decimal | None = Field(None, description='Деньги')
    secondName: str | None = Field(None, examples=['Тестов'])
    sex: Sex | None = Field(None, description='Пол', examples=['MALE'])
