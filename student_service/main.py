##main.py
from fastapi import FastAPI, HTTPException, status, Query
from models import Student, StudentCreate, StudentUpdate, StudentSearch
from service import StudentService
from typing import List, Optional

# Create FastAPI app
app = FastAPI(
    title="Student Microservice",
    description="Microservice for managing student information in School Management System",
    version="1.0.0"
)

# Create service instance
student_service = StudentService()
# ========== Root and Health Endpoints ==========

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Student Microservice is running",
        "version": "1.0.0",
        "endpoints": {
            "GET /health": "Health check",
            "GET /students": "Get all students",
            "GET /students/{id}": "Get student by ID",
            "GET /students/email/{email}": "Get student by email",
            "GET /students/grade/{grade}": "Get students by grade",
            "GET /students/search": "Search students",
            "GET /students/statistics/grade": "Get student count by grade",
            "GET /students/recent/{days}": "Get recently enrolled students",
            "POST /students": "Create new student",
            "PUT /students/{id}": "Update student",
            "DELETE /students/{id}": "Delete student"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "student-service",
        "port": 8001,
        "timestamp": "2026-03-20T10:00:00Z"
    }

# ========== Student Endpoints ==========

@app.get("/students", response_model=List[Student])
def get_all_students():
    """Get all students"""
    return student_service.get_all_students()

@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    """Get student by ID"""
    student = student_service.get_student_by_id(student_id)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found"
        )
    return student

@app.get("/students/email/{email}", response_model=Student)
def get_student_by_email(email: str):
    """Get student by email"""
    student = student_service.get_student_by_email(email)
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with email {email} not found"
        )
    return student

@app.get("/students/grade/{grade}", response_model=List[Student])
def get_students_by_grade(grade: int):
    """Get all students in a specific grade"""
    if grade < 1 or grade > 13:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Grade must be between 1 and 13"
        )
    return student_service.get_students_by_grade(grade)

@app.get("/students/search", response_model=List[Student])
def search_students(
    first_name: Optional[str] = Query(None, description="Search by first name"),
    last_name: Optional[str] = Query(None, description="Search by last name"),
    grade: Optional[int] = Query(None, description="Search by grade")
):
    """Search students by various criteria"""
    return student_service.search_students(first_name, last_name, grade)

@app.get("/students/statistics/grade")
def get_student_count_by_grade():
    """Get student count grouped by grade"""
    return student_service.get_student_count_by_grade()

@app.get("/students/recent/{days}")
def get_recent_students(days: int = 30):
    """Get students enrolled in the last X days"""
    if days < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Days must be a positive integer"
        )
    return student_service.get_recent_students(days)

@app.post("/students", response_model=Student, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    """Create a new student"""
    # Validate email format (basic validation)
    if "@" not in student.email or "." not in student.email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid email format"
        )
    
    # Validate grade
    if student.grade < 1 or student.grade > 13:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Grade must be between 1 and 13"
        )
    
    # Validate date of birth format (basic)
    try:
        from datetime import datetime
        datetime.strptime(student.date_of_birth, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Date of birth must be in YYYY-MM-DD format"
        )
    
    new_student = student_service.create_student(student)
    
    if not new_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Student with email {student.email} already exists"
        )
    
    return new_student

@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, student: StudentUpdate):
    """Update an existing student"""
    # Validate grade if provided
    if student.grade is not None and (student.grade < 1 or student.grade > 13):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Grade must be between 1 and 13"
        )
    
    updated_student = student_service.update_student(student_id, student)
    
    if updated_student is None:
        # Check if student exists
        existing = student_service.get_student_by_id(student_id)
        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Student with ID {student_id} not found"
            )
        else:
            # Student exists but update failed (likely due to email conflict)
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already exists"
            )
    
    return updated_student

@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):
    """Delete a student"""
    success = student_service.delete_student(student_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found"
        )
    
    return None

# ========== Additional Utility Endpoints ==========

@app.get("/students/count/total")
def get_total_student_count():
    """Get total number of students"""
    return {"total_students": len(student_service.get_all_students())}

@app.get("/students/grade/{grade}/count")
def get_student_count_for_grade(grade: int):
    """Get number of students in a specific grade"""
    if grade < 1 or grade > 13:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Grade must be between 1 and 13"
        )
    students = student_service.get_students_by_grade(grade)
    return {"grade": grade, "student_count": len(students)}

# Run the application
if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*50)
    print("👨‍🎓 Student Service Starting...")
    print("="*50)
    print("📡 Port: 8001")
    print("📚 Swagger UI: http://localhost:8001/docs")
    print("🔍 Health Check: http://localhost:8001/health")
    print("="*50 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=True)
