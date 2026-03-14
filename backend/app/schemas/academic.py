from pydantic import BaseModel

class ClassCreate(BaseModel):
    name: str

class ClassOut(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

class SectionCreate(BaseModel):
    name: str
    class_id: int

class SectionOut(BaseModel):
    id: int
    name: str
    class_id: int

    class Config:
        from_attributes = True

class SubjectCreate(BaseModel):
    name: str

class SubjectOut(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

class AssignTeacherRequest(BaseModel):
    teacher_id: int
    subject_id: int
    section_id: int

class EnrollStudentRequest(BaseModel):
    student_id: int
    section_id: int