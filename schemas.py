
from pydantic import BaseModel, ConfigDict


# CREATE USER SCHEMA
class UserCreate(BaseModel):
    name: str
    email: str


# UPDATE USER SCHEMA
class UpdateUser(BaseModel):
    name: str
    email: str


# USER RESPONSE SCHEMA
class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    model_config = ConfigDict(from_attributes=True)
