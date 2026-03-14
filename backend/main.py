from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, admin, teacher, student
from db.session import Base, engine
from app.models import user, academic, doubt
import traceback

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AskCampus API",
    description="Doubt Management System for educational institutions",
    version="1.0.0"
)

# ── CORS ── allows frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    error_detail = traceback.format_exc()
    print("FULL ERROR:", error_detail)
    return JSONResponse(status_code=500, content={"detail": str(exc)})

app.include_router(auth.router,    prefix="/api/auth",    tags=["Auth"])
app.include_router(admin.router,   prefix="/api/admin",   tags=["Admin"])
app.include_router(teacher.router, prefix="/api/teacher", tags=["Teacher"])
app.include_router(student.router, prefix="/api/student", tags=["Student"])

@app.get("/")
def root():
    return {"message": "AskCampus API is running"}