from pydantic import BaseModel


class RoleDto(BaseModel):
    id: int | None = None
    name: str | None = None
