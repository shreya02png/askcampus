from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import require_role, get_current_user
from app.models.academic import StudentEnrollment, TeacherAssignment
from app.models.doubt import Doubt
from app.models.user import User
from db.session import get_db
from pydantic import BaseModel

router = APIRouter()

class DoubtCreate(BaseModel):
    title: str
    description: str
    subject_id: int

@router.get("/my-subjects")
def my_subjects(current_user: User = Depends(require_role("student")), db: Session = Depends(get_db)):
    enrollment = db.query(StudentEnrollment).filter(StudentEnrollment.student_id == current_user.id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Not enrolled in any section")
    assignments = db.query(TeacherAssignment).filter(TeacherAssignment.section_id == enrollment.section_id).all()
    return [{"subject_id": a.subject_id, "section_id": a.section_id} for a in assignments]

@router.get("/doubts")
def browse_doubts(current_user: User = Depends(require_role("student")), db: Session = Depends(get_db)):
    enrollment = db.query(StudentEnrollment).filter(StudentEnrollment.student_id == current_user.id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Not enrolled in any section")
    doubts = db.query(Doubt).filter(Doubt.section_id == enrollment.section_id).all()
    return [{"id": d.id, "title": d.title, "status": d.status} for d in doubts]

@router.get("/doubts/search")
def search_doubts(q: str, current_user: User = Depends(require_role("student")), db: Session = Depends(get_db)):
    enrollment = db.query(StudentEnrollment).filter(StudentEnrollment.student_id == current_user.id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Not enrolled")
    results = db.query(Doubt).filter(
        Doubt.section_id == enrollment.section_id,
        Doubt.title.ilike(f"%{q}%")
    ).all()
    return [{"id": d.id, "title": d.title, "status": d.status} for d in results]

@router.post("/doubts")
def post_doubt(data: DoubtCreate, current_user: User = Depends(require_role("student")), db: Session = Depends(get_db)):
    enrollment = db.query(StudentEnrollment).filter(StudentEnrollment.student_id == current_user.id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Not enrolled in any section")
    doubt = Doubt(
        title=data.title,
        description=data.description,
        subject_id=data.subject_id,
        section_id=enrollment.section_id,
        student_id=current_user.id
    )
    db.add(doubt)
    db.commit()
    db.refresh(doubt)
    return {"id": doubt.id, "title": doubt.title, "status": doubt.status}

@router.get("/doubts/{doubt_id}")
def get_doubt(doubt_id: int, current_user: User = Depends(require_role("student")), db: Session = Depends(get_db)):
    doubt = db.query(Doubt).filter(Doubt.id == doubt_id).first()
    if not doubt:
        raise HTTPException(status_code=404, detail="Doubt not found")
    return {"id": doubt.id, "title": doubt.title, "description": doubt.description, "status": doubt.status}