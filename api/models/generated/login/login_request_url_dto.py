from dataclasses import dataclass

from pydantic import BaseModel, Field, ConfigDict


@dataclass
class LoginRequestURL(BaseModel):
    password: str | None = Field(None, description='y0urpa55w0rd')
    username: str | None = Field(None, description='user@mail.ru')

    model_config = ConfigDict(extra="forbid")
