from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import Optional

class LoginRequest(BaseModel):
    username: str
    password: str

class LabResponse(BaseModel):
    id: UUID
    title: str
    description: Optional[str]
    difficulty: str
    points: int
    class Config:
        from_attributes = True

class StartLabRequest(BaseModel):
    lab_id: UUID

class SubmitFlagRequest(BaseModel):
    lab_id: UUID
    flag: str

class InstanceResponse(BaseModel):
    id: UUID
    status: str
    expires_at: datetime
