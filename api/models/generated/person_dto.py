from dataclasses import dataclass

from pydantic import BaseModel, ConfigDict

from api.models.enums.sex_enum import Sex


@dataclass
class PersonDto(BaseModel):
    id: int | None = None
    firstName: str | None = None
    secondName: str | None = None
    age: int | None = None
    sex: Sex | None = None
    money: float | None = None

    model_config = ConfigDict(extra="forbid")
