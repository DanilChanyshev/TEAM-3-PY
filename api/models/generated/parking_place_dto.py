from dataclasses import dataclass

from pydantic import BaseModel, Field, ConfigDict


@dataclass
class ParkingPlace(BaseModel):
    id: int | None = Field(None, description='Идентификатор', examples=[10])
    isCovered: bool | None = Field(None, description='Крытое')
    isWarm: bool | None = Field(None, description='Отапливаемое')
    placesCount: int | None = Field(
        None, description='Количество машиномест', examples=[24]
    )

    model_config = ConfigDict(extra="forbid")
