from dataclasses import dataclass
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict

from api.models.generated.parking_place_dto import ParkingPlace


@dataclass
class House(BaseModel):
    floorCount: int | None = Field(None, description='Количество этажей', examples=[5])
    id: int | None = Field(None, description='Идентификатор', examples=[10])
    parkingPlaces: list[ParkingPlace] | None = Field(
        None, description='Парковочные места'
    )
    price: Decimal | None = Field(None, description='Стоимость')

    model_config = ConfigDict(extra="forbid")
