from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import require_role, get_current_user
from app.models.user import User, RoleEnum
from app.models.academic import Class, Section, Subject, TeacherAssignment, StudentEnrollment
from app.core.security import hash_password
from db.session import get_db
from pydantic import BaseModel

router = APIRouter()

# --- Schemas ---
class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: RoleEnum

class ClassCreate(BaseModel):
    name: str

class SectionCreate(BaseModel):
    name: str
    class_id: int

class SubjectCreate(BaseModel):
    name: str

class AssignTeacherRequest(BaseModel):
    teacher_id: int
    subject_id: int
    section_id: int

class EnrollStudentRequest(BaseModel):
    student_id: int
    section_id: int

# --- Routes ---
@router.post("/users")
def create_user(data: UserCreate, db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(name=data.name, email=data.email, password=hash_password(data.password), role=data.role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id, "name": user.name, "email": user.email, "role": user.role}

@router.get("/users")
def list_users(db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    users = db.query(User).all()
    return [{"id": u.id, "name": u.name, "email": u.email, "role": u.role} for u in users]

@router.post("/classes")
def create_class(data: ClassCreate, db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    obj = Class(name=data.name)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return {"id": obj.id, "name": obj.name}

@router.post("/sections")
def create_section(data: SectionCreate, db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    obj = Section(name=data.name, class_id=data.class_id)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return {"id": obj.id, "name": obj.name, "class_id": obj.class_id}

@router.post("/subjects")
def create_subject(data: SubjectCreate, db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    obj = Subject(name=data.name)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return {"id": obj.id, "name": obj.name}

@router.post("/assign-teacher")
def assign_teacher(data: AssignTeacherRequest, db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    obj = TeacherAssignment(teacher_id=data.teacher_id, subject_id=data.subject_id, section_id=data.section_id)
    db.add(obj)
    db.commit()
    return {"message": "Teacher assigned successfully"}

@router.post("/enroll-student")
def enroll_student(data: EnrollStudentRequest, db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    obj = StudentEnrollment(student_id=data.student_id, section_id=data.section_id)
    db.add(obj)
    db.commit()
    return {"message": "Student enrolled successfully"}
@router.get("/classes")
def list_classes(db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    return db.query(Class).all()

@router.get("/sections")
def list_sections(db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    return db.query(Section).all()

@router.get("/subjects")
def list_subjects(db: Session = Depends(get_db), current_user: User = Depends(require_role("admin"))):
    return db.query(Subject).all()