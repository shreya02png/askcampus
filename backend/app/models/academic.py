from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from db.session import Base

class Class(Base):
    __tablename__ = "classes"

    id       = Column(Integer, primary_key=True, index=True)
    name     = Column(String, nullable=False)
    sections = relationship("Section", back_populates="class_")

class Section(Base):
    __tablename__ = "sections"

    id       = Column(Integer, primary_key=True, index=True)
    name     = Column(String, nullable=False)
    class_id = Column(Integer, ForeignKey("classes.id"))
    class_   = relationship("Class", back_populates="sections")

class Subject(Base):
    __tablename__ = "subjects"

    id   = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

class TeacherAssignment(Base):
    __tablename__ = "teacher_assignments"

    id         = Column(Integer, primary_key=True, index=True)
    teacher_id = Column(Integer, ForeignKey("users.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    section_id = Column(Integer, ForeignKey("sections.id"))

class StudentEnrollment(Base):
    __tablename__ = "student_enrollments"

    id         = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    section_id = Column(Integer, ForeignKey("sections.id"))