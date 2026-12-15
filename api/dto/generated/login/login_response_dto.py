from pydantic import BaseModel, Field


class LoginResponse(BaseModel):
    access_token: str | None = Field(None, examples=['yhsHOKmfsiiemslUYFAWBLMPmfdfusi'])
