from dataclasses import dataclass
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


@dataclass
class Car(BaseModel):
    engineType: str | None = Field(
        None,
        description='Тип двигателя. Возможные - Diesel, CNG, Hydrogenic, Electric, PHEV, Gasoline',
        examples=['Diesel'],
    )
    id: int | None = Field(None, examples=[10])
    mark: str | None = Field(None, examples=['Марка'])
    model: str | None = Field(None, examples=['Модель'])
    price: Decimal | None = Field(None, description='Стоимость', examples=[10000.99])

    model_config = ConfigDict(extra="forbid")
