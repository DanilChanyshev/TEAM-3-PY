from pydantic import BaseModel, Field


class LoginRequestURL(BaseModel):
    password: str | None = Field(None, description='y0urpa55w0rd')
    username: str | None = Field(None, description='user@mail.ru')
