from pydantic import BaseModel
from datetime import datetime
from enum import Enum


class DocumentStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"


class DocumentResponse(BaseModel):
    id: str
    filename: str
    status: DocumentStatus
    uploaded_by: str
    created_at: datetime

    class Config:
        from_attributes = True
