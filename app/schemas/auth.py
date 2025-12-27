from pydantic import BaseModel, Field


class Token(BaseModel):
    access_token: str
    token_type: str


class LoginRequest(BaseModel):
    username: str
    password: str = Field(..., max_length=72, description="Password must be 72 characters or less")

