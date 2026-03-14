from pydantic import BaseModel
from datetime import datetime
from app.models.doubt import DoubtStatus

class DoubtCreate(BaseModel):
    title: str
    description: str
    subject_id: int

class DoubtOut(BaseModel):
    id: int
    title: str
    description: str
    status: DoubtStatus
    created_at: datetime
    student_id: int
    subject_id: int
    section_id: int

    class Config:
        from_attributes = True

class AnswerCreate(BaseModel):
    content: str

class AnswerOut(BaseModel):
    id: int
    content: str
    teacher_id: int
    updated_at: datetime

    class Config:
        from_attributes = True