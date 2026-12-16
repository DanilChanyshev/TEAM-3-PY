from dataclasses import dataclass

from pydantic import BaseModel, ConfigDict


@dataclass
class RoleDto(BaseModel):
    id: int | None = None
    name: str | None = None

    model_config = ConfigDict(extra="forbid")
