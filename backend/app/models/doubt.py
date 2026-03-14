from sqlalchemy import Column, Integer, String, Text, ForeignKey, Enum, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from db.session import Base
import enum

class DoubtStatus(str, enum.Enum):
    pending  = "pending"
    answered = "answered"

class Doubt(Base):
    __tablename__ = "doubts"

    id          = Column(Integer, primary_key=True, index=True)
    title       = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    status      = Column(Enum(DoubtStatus), default=DoubtStatus.pending)
    created_at  = Column(DateTime, default=datetime.utcnow)

    student_id  = Column(Integer, ForeignKey("users.id"))
    subject_id  = Column(Integer, ForeignKey("subjects.id"))
    section_id  = Column(Integer, ForeignKey("sections.id"))

    answer      = relationship("Answer", uselist=False, back_populates="doubt")

class Answer(Base):
    __tablename__ = "answers"

    id         = Column(Integer, primary_key=True, index=True)
    content    = Column(Text, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    doubt_id   = Column(Integer, ForeignKey("doubts.id"), unique=True)
    teacher_id = Column(Integer, ForeignKey("users.id"))

    doubt      = relationship("Doubt", back_populates="answer")