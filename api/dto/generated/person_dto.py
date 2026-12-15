from pydantic import BaseModel

from api.dto.enums.sex_enum import Sex


class PersonDto(BaseModel):
    id: int | None = None
    firstName: str | None = None
    secondName: str | None = None
    age: int | None = None
    sex: Sex | None = None
    money: float | None = None
