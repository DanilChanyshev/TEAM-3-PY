from pydantic import BaseModel, Field


class LoginRequestJson(BaseModel):
    password: str | None = Field(None, examples=['y0urpa55w0rd'])
    username: str | None = Field(None, examples=['user@email.com'])
