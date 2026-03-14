from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import require_role, get_current_user
from app.models.academic import TeacherAssignment
from app.models.doubt import Doubt, Answer, DoubtStatus
from app.models.user import User
from db.session import get_db
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

class AnswerCreate(BaseModel):
    content: str

@router.get("/my-assignments")
def my_assignments(current_user: User = Depends(require_role("teacher")), db: Session = Depends(get_db)):
    assignments = db.query(TeacherAssignment).filter(TeacherAssignment.teacher_id == current_user.id).all()
    return [{"id": a.id, "subject_id": a.subject_id, "section_id": a.section_id} for a in assignments]

@router.get("/doubts")
def view_doubts(current_user: User = Depends(require_role("teacher")), db: Session = Depends(get_db)):
    assignments = db.query(TeacherAssignment).filter(TeacherAssignment.teacher_id == current_user.id).all()
    doubts = []
    for a in assignments:
        result = db.query(Doubt).filter(
            Doubt.subject_id == a.subject_id,
            Doubt.section_id == a.section_id
        ).all()
        doubts.extend(result)
    return [{"id": d.id, "title": d.title, "description": d.description, "status": d.status} for d in doubts]

@router.post("/doubts/{doubt_id}/answer")
def post_answer(doubt_id: int, data: AnswerCreate, current_user: User = Depends(require_role("teacher")), db: Session = Depends(get_db)):
    doubt = db.query(Doubt).filter(Doubt.id == doubt_id).first()
    if not doubt:
        raise HTTPException(status_code=404, detail="Doubt not found")
    if doubt.answer:
        raise HTTPException(status_code=400, detail="Already answered. Use PUT to update.")
    answer = Answer(content=data.content, doubt_id=doubt_id, teacher_id=current_user.id)
    doubt.status = DoubtStatus.answered
    db.add(answer)
    db.commit()
    db.refresh(answer)
    return {"id": answer.id, "content": answer.content, "teacher_id": answer.teacher_id}

@router.put("/doubts/{doubt_id}/answer")
def update_answer(doubt_id: int, data: AnswerCreate, current_user: User = Depends(require_role("teacher")), db: Session = Depends(get_db)):
    answer = db.query(Answer).filter(Answer.doubt_id == doubt_id, Answer.teacher_id == current_user.id).first()
    if not answer:
        raise HTTPException(status_code=404, detail="Answer not found or not yours")
    answer.content = data.content
    answer.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(answer)
    return {"id": answer.id, "content": answer.content}