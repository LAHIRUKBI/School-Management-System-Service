from fastapi import FastAPI, HTTPException, status, Query
from models import Teacher, TeacherCreate, TeacherUpdate, TeacherSearch
from service import TeacherService
from typing import List, Optional
from datetime import datetime

# Create FastAPI app
app = FastAPI(
    title="Teacher Microservice",
    description="Microservice for managing teacher information in School Management System",
    version="1.0.0"
)

# Create service instance
teacher_service = TeacherService()

# ========== Root and Health Endpoints ==========

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Teacher Microservice is running",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "GET /health": "Health check",
            "GET /teachers": "Get all teachers",
            "GET /teachers/{id}": "Get teacher by ID",
            "GET /teachers/email/{email}": "Get teacher by email",
            "GET /teachers/specialization/{specialization}": "Get teachers by specialization",
            "GET /teachers/search": "Search teachers",
            "GET /teachers/statistics/specialization": "Get teacher count by specialization",
            "GET /teachers/statistics/overall": "Get overall teacher statistics",
            "GET /teachers/recent/{days}": "Get recently joined teachers",
            "POST /teachers": "Create new teacher",
            "PUT /teachers/{id}": "Update teacher",
            "DELETE /teachers/{id}": "Delete teacher"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "teacher-service",
        "port": 8002,
        "timestamp": datetime.now().isoformat()
    }

# ========== Teacher Endpoints ==========

@app.get("/teachers", response_model=List[Teacher])
def get_all_teachers():
    """Get all teachers"""
    return teacher_service.get_all_teachers()

@app.get("/teachers/{teacher_id}", response_model=Teacher)
def get_teacher(teacher_id: int):
    """Get teacher by ID"""
    teacher = teacher_service.get_teacher_by_id(teacher_id)
    if not teacher:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Teacher with ID {teacher_id} not found"
        )
    return teacher

@app.get("/teachers/email/{email}", response_model=Teacher)
def get_teacher_by_email(email: str):
    """Get teacher by email"""
    teacher = teacher_service.get_teacher_by_email(email)
    if not teacher:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Teacher with email {email} not found"
        )
    return teacher

@app.get("/teachers/specialization/{specialization}", response_model=List[Teacher])
def get_teachers_by_specialization(specialization: str):
    """Get all teachers with a specific specialization"""
    teachers = teacher_service.get_teachers_by_specialization(specialization)
    if not teachers:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No teachers found with specialization: {specialization}"
        )
    return teachers

@app.get("/teachers/search", response_model=List[Teacher])
def search_teachers(
    first_name: Optional[str] = Query(None, description="Search by first name"),
    last_name: Optional[str] = Query(None, description="Search by last name"),
    specialization: Optional[str] = Query(None, description="Search by specialization")
):
    """Search teachers by various criteria"""
    return teacher_service.search_teachers(first_name, last_name, specialization)

@app.get("/teachers/statistics/specialization")
def get_teacher_count_by_specialization():
    """Get teacher count grouped by specialization"""
    return teacher_service.get_teacher_count_by_specialization()

@app.get("/teachers/statistics/overall")
def get_teacher_statistics():
    """Get overall teacher statistics"""
    return teacher_service.get_teacher_statistics()

@app.get("/teachers/recent/{days}")
def get_recent_teachers(days: int = 30):
    """Get teachers who joined in the last X days"""
    if days < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Days must be a positive integer"
        )
    return teacher_service.get_recent_teachers(days)

@app.post("/teachers", response_model=Teacher, status_code=status.HTTP_201_CREATED)
def create_teacher(teacher: TeacherCreate):
    """Create a new teacher"""
    # Validate email format
    if "@" not in teacher.email or "." not in teacher.email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )
    
    # Validate specialization
    if not teacher.specialization or len(teacher.specialization) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Specialization must be at least 2 characters long"
        )
    
    # Validate qualification
    if not teacher.qualification or len(teacher.qualification) < 5:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Qualification must be at least 5 characters long"
        )
    
    # Validate salary if provided
    if teacher.salary is not None and teacher.salary < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Salary cannot be negative"
        )
    
    new_teacher = teacher_service.create_teacher(teacher)
    
    if not new_teacher:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Teacher with email {teacher.email} already exists"
        )
    
    return new_teacher

@app.put("/teachers/{teacher_id}", response_model=Teacher)
def update_teacher(teacher_id: int, teacher: TeacherUpdate):
    """Update an existing teacher"""
    # Validate salary if provided
    if teacher.salary is not None and teacher.salary < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Salary cannot be negative"
        )
    
    updated_teacher = teacher_service.update_teacher(teacher_id, teacher)
    
    if updated_teacher is None:
        # Check if teacher exists
        existing = teacher_service.get_teacher_by_id(teacher_id)
        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Teacher with ID {teacher_id} not found"
            )
        else:
            # Teacher exists but update failed (likely due to email conflict)
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists"
            )
    
    return updated_teacher

@app.delete("/teachers/{teacher_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_teacher(teacher_id: int):
    """Delete a teacher"""
    success = teacher_service.delete_teacher(teacher_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Teacher with ID {teacher_id} not found"
        )
    
    return None

# ========== Additional Utility Endpoints ==========

@app.get("/teachers/count/total")
def get_total_teacher_count():
    """Get total number of teachers"""
    return {"total_teachers": len(teacher_service.get_all_teachers())}

@app.get("/teachers/specialization/{specialization}/count")
def get_teacher_count_for_specialization(specialization: str):
    """Get number of teachers with a specific specialization"""
    teachers = teacher_service.get_teachers_by_specialization(specialization)
    return {"specialization": specialization, "teacher_count": len(teachers)}

# Run the application
if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("👨‍🏫 Teacher Service Starting...")
    print("="*60)
    print("📡 Port: 8002")
    print("📚 Swagger UI: http://localhost:8002/docs")
    print("🔍 Health Check: http://localhost:8002/health")
    print("\n📋 Available Endpoints:")
    print("   GET  /teachers")
    print("   GET  /teachers/{id}")
    print("   GET  /teachers/email/{email}")
    print("   GET  /teachers/specialization/{specialization}")
    print("   GET  /teachers/search")
    print("   GET  /teachers/statistics/specialization")
    print("   GET  /teachers/statistics/overall")
    print("   GET  /teachers/recent/{days}")
    print("   GET  /teachers/count/total")
    print("   POST /teachers")
    print("   PUT  /teachers/{id}")
    print("   DELETE /teachers/{id}")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8002, reload=True)