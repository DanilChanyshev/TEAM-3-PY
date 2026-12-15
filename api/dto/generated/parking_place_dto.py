from pydantic import BaseModel, Field


class ParkingPlace(BaseModel):
    id: int | None = Field(None, description='Идентификатор', examples=[10])
    isCovered: bool | None = Field(None, description='Крытое')
    isWarm: bool | None = Field(None, description='Отапливаемое')
    placesCount: int | None = Field(
        None, description='Количество машиномест', examples=[24]
    )
