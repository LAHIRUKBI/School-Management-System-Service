from fastapi import FastAPI, HTTPException, status, Query
from models import (
    Exam, ExamCreate, ExamUpdate,
    ExamResult, ExamResultCreate, ExamResultUpdate,
    StudentSummary, ExamStatistics
)
from service import ExamService
from typing import List, Optional
from datetime import datetime

# Create FastAPI app
app = FastAPI(
    title="Exam Microservice",
    description="Microservice for managing exams and results in School Management System",
    version="1.0.0"
)

# Create service instance
exam_service = ExamService()

# ========== Root and Health Endpoints ==========

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Exam Microservice is running",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "Exams": {
                "GET /exams": "Get all exams",
                "GET /exams/{id}": "Get exam by ID",
                "GET /exams/course/{course_id}": "Get exams by course",
                "GET /exams/type/{exam_type}": "Get exams by type",
                "GET /exams/upcoming": "Get upcoming exams",
                "GET /exams/past": "Get past exams",
                "POST /exams": "Create new exam",
                "PUT /exams/{id}": "Update exam",
                "DELETE /exams/{id}": "Delete exam"
            },
            "Results": {
                "GET /results": "Get all results",
                "GET /results/{id}": "Get result by ID",
                "GET /results/exam/{exam_id}": "Get results by exam",
                "GET /results/student/{student_id}": "Get results by student",
                "GET /results/course/{course_id}": "Get results by course",
                "POST /results": "Create new result",
                "PUT /results/{id}": "Update result",
                "DELETE /results/{id}": "Delete result"
            },
            "Statistics": {
                "GET /statistics/student/{student_id}": "Get student summary",
                "GET /statistics/student/{student_id}/trend": "Get student performance trend",
                "GET /statistics/exam/{exam_id}": "Get exam statistics",
                "GET /statistics/course/{course_id}": "Get course statistics"
            }
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "exam-service",
        "port": 8006,
        "timestamp": datetime.now().isoformat()
    }

# ========== Exam Endpoints ==========

@app.get("/exams", response_model=List[Exam])
def get_all_exams():
    """Get all exams"""
    return exam_service.get_all_exams()

@app.get("/exams/{exam_id}", response_model=Exam)
def get_exam(exam_id: int):
    """Get exam by ID"""
    exam = exam_service.get_exam_by_id(exam_id)
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Exam with ID {exam_id} not found"
        )
    return exam

@app.get("/exams/course/{course_id}", response_model=List[Exam])
def get_exams_by_course(course_id: int):
    """Get all exams for a specific course"""
    return exam_service.get_exams_by_course(course_id)

@app.get("/exams/type/{exam_type}", response_model=List[Exam])
def get_exams_by_type(exam_type: str):
    """Get all exams of a specific type"""
    valid_types = ["midterm", "final", "quiz", "assignment"]
    if exam_type.lower() not in valid_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid exam type. Must be one of: {valid_types}"
        )
    return exam_service.get_exams_by_type(exam_type.lower())

@app.get("/exams/upcoming", response_model=List[Exam])
def get_upcoming_exams():
    """Get upcoming exams"""
    return exam_service.get_upcoming_exams()

@app.get("/exams/past", response_model=List[Exam])
def get_past_exams():
    """Get past exams"""
    return exam_service.get_past_exams()

@app.post("/exams", response_model=Exam, status_code=status.HTTP_201_CREATED)
def create_exam(exam: ExamCreate):
    """Create a new exam"""
    # Validate exam type
    valid_types = ["midterm", "final", "quiz", "assignment"]
    if exam.exam_type.lower() not in valid_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid exam type. Must be one of: {valid_types}"
        )
    
    # Validate marks
    if exam.passing_marks > exam.total_marks:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Passing marks cannot exceed total marks"
        )
    
    if exam.passing_marks < 0 or exam.total_marks <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Marks must be positive numbers"
        )
    
    # Validate duration
    if exam.duration_minutes < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Duration cannot be negative"
        )
    
    # Validate date format
    try:
        datetime.strptime(exam.exam_date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Exam date must be in YYYY-MM-DD format"
        )
    
    return exam_service.create_exam(exam)

@app.put("/exams/{exam_id}", response_model=Exam)
def update_exam(exam_id: int, exam: ExamUpdate):
    """Update an existing exam"""
    # Validate exam type if provided
    if exam.exam_type:
        valid_types = ["midterm", "final", "quiz", "assignment"]
        if exam.exam_type.lower() not in valid_types:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid exam type. Must be one of: {valid_types}"
            )
    
    # Validate marks if both provided
    if exam.passing_marks is not None and exam.total_marks is not None:
        if exam.passing_marks > exam.total_marks:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Passing marks cannot exceed total marks"
            )
    
    updated_exam = exam_service.update_exam(exam_id, exam)
    
    if not updated_exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Exam with ID {exam_id} not found"
        )
    
    return updated_exam

@app.delete("/exams/{exam_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_exam(exam_id: int):
    """Delete an exam"""
    success = exam_service.delete_exam(exam_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Exam with ID {exam_id} not found"
        )
    
    return None

# ========== Exam Result Endpoints ==========

@app.get("/results", response_model=List[ExamResult])
def get_all_results():
    """Get all exam results"""
    return exam_service.get_all_results()

@app.get("/results/{result_id}", response_model=ExamResult)
def get_result(result_id: int):
    """Get result by ID"""
    result = exam_service.get_result_by_id(result_id)
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Result with ID {result_id} not found"
        )
    
    return result

@app.get("/results/exam/{exam_id}", response_model=List[ExamResult])
def get_results_by_exam(exam_id: int):
    """Get all results for a specific exam"""
    # Check if exam exists
    exam = exam_service.get_exam_by_id(exam_id)
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Exam with ID {exam_id} not found"
        )
    
    return exam_service.get_results_by_exam(exam_id)

@app.get("/results/student/{student_id}", response_model=List[ExamResult])
def get_results_by_student(student_id: int):
    """Get all results for a specific student"""
    return exam_service.get_results_by_student(student_id)

@app.get("/results/course/{course_id}", response_model=List[ExamResult])
def get_results_by_course(course_id: int):
    """Get all results for a specific course"""
    return exam_service.get_results_by_course(course_id)

@app.post("/results", response_model=ExamResult, status_code=status.HTTP_201_CREATED)
def create_result(result: ExamResultCreate):
    """Create a new exam result"""
    # Check if exam exists
    exam = exam_service.get_exam_by_id(result.exam_id)
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Exam with ID {result.exam_id} not found"
        )
    
    # Validate marks
    if result.marks_obtained > exam.total_marks:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Marks obtained ({result.marks_obtained}) cannot exceed total marks ({exam.total_marks})"
        )
    
    if result.marks_obtained < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Marks obtained cannot be negative"
        )
    
    new_result = exam_service.create_result(result)
    
    if not new_result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create result"
        )
    
    return new_result

@app.put("/results/{result_id}", response_model=ExamResult)
def update_result(result_id: int, result: ExamResultUpdate):
    """Update an existing result"""
    # Get existing result to check exam
    existing_result = exam_service.get_result_by_id(result_id)
    if not existing_result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Result with ID {result_id} not found"
        )
    
    # Validate marks if being updated
    if result.marks_obtained is not None:
        exam = exam_service.get_exam_by_id(existing_result.exam_id)
        if result.marks_obtained > exam.total_marks:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Marks obtained cannot exceed total marks ({exam.total_marks})"
            )
        if result.marks_obtained < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Marks obtained cannot be negative"
            )
    
    updated_result = exam_service.update_result(result_id, result)
    
    return updated_result

@app.delete("/results/{result_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_result(result_id: int):
    """Delete a result"""
    success = exam_service.delete_result(result_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Result with ID {result_id} not found"
        )
    
    return None

# ========== Statistics Endpoints ==========

@app.get("/statistics/student/{student_id}")
def get_student_summary(student_id: int):
    """Get exam summary for a student"""
    return exam_service.get_student_summary(student_id)

@app.get("/statistics/student/{student_id}/trend")
def get_student_performance_trend(student_id: int):
    """Get performance trend for a student"""
    return exam_service.get_student_performance_trend(student_id)

@app.get("/statistics/exam/{exam_id}")
def get_exam_statistics(exam_id: int):
    """Get statistics for an exam"""
    statistics = exam_service.get_exam_statistics(exam_id)
    
    if not statistics:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Exam with ID {exam_id} not found"
        )
    
    return statistics

@app.get("/statistics/course/{course_id}")
def get_course_statistics(course_id: int):
    """Get statistics for all exams in a course"""
    return exam_service.get_course_statistics(course_id)

# Run the application
if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("📝 Exam Service Starting...")
    print("="*60)
    print("📡 Port: 8006")
    print("📚 Swagger UI: http://localhost:8006/docs")
    print("🔍 Health Check: http://localhost:8006/health")
    print("\n📋 Available Endpoints:")
    print("   GET  /exams")
    print("   GET  /exams/{id}")
    print("   GET  /exams/course/{course_id}")
    print("   GET  /exams/type/{exam_type}")
    print("   GET  /exams/upcoming")
    print("   GET  /exams/past")
    print("   POST /exams")
    print("   PUT  /exams/{id}")
    print("   DELETE /exams/{id}")
    print("   GET  /results")
    print("   GET  /results/exam/{exam_id}")
    print("   GET  /results/student/{student_id}")
    print("   POST /results")
    print("   PUT  /results/{id}")
    print("   DELETE /results/{id}")
    print("   GET  /statistics/student/{student_id}")
    print("   GET  /statistics/exam/{exam_id}")
    print("   GET  /statistics/course/{course_id}")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8006, reload=True) 
