from dataclasses import dataclass

from pydantic import BaseModel, Field, ConfigDict


@dataclass
class LoginResponse(BaseModel):
    access_token: str | None = Field(None, examples=['yhsHOKmfsiiemslUYFAWBLMPmfdfusi'])

    model_config = ConfigDict(extra="forbid")
