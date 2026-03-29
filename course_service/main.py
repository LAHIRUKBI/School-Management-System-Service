from fastapi import FastAPI, HTTPException, status
from models import Course, CourseCreate, CourseUpdate
from service import CourseService
from typing import List

# Create FastAPI app
app = FastAPI(
    title="Course Microservice",
    description="Microservice for managing courses",
    version="1.0.0"
)

# Create service instance
course_service = CourseService()

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Course Microservice is running",
        "endpoints": {
            "GET /courses": "Get all courses",
            "GET /courses/{id}": "Get course by ID",
            "GET /courses/code/{code}": "Get course by code",
            "POST /courses": "Create new course",
            "PUT /courses/{id}": "Update course",
            "DELETE /courses/{id}": "Delete course"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "course-service",
        "port": 8003
    }

@app.get("/courses", response_model=List[Course])
def get_all_courses():
    """Get all courses"""
    return course_service.get_all_courses()

@app.get("/courses/{course_id}", response_model=Course)
def get_course(course_id: int):
    """Get course by ID"""
    course = course_service.get_course_by_id(course_id)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with ID {course_id} not found"
        )
    return course

@app.get("/courses/code/{code}", response_model=Course)
def get_course_by_code(code: str):
    """Get course by code"""
    course = course_service.get_course_by_code(code)
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with code {code} not found"
        )
    return course

@app.post("/courses", response_model=Course, status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate):
    """Create new course"""
    # Check if course with same code exists
    existing = course_service.get_course_by_code(course.code)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Course with code {course.code} already exists"
        )
    
    new_course = course_service.create_course(course)
    return new_course

@app.put("/courses/{course_id}", response_model=Course)
def update_course(course_id: int, course: CourseUpdate):
    """Update course"""
    updated_course = course_service.update_course(course_id, course)
    
    if updated_course is None:
        # Check if course exists
        existing = course_service.get_course_by_id(course_id)
        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Course with ID {course_id} not found"
            )
        else:
            # Course exists but code conflict
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Course code already exists"
            )
    
    return updated_course

@app.delete("/courses/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int):
    """Delete course"""
    success = course_service.delete_course(course_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with ID {course_id} not found"
        )
    return None

# Run the application
if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*50)
    print("🚀 Course Service Starting...")
    print("="*50)
    print("📡 Port: 8003")
    print("📚 Swagger UI: http://localhost:8003/docs")
    print("🔍 Health Check: http://localhost:8003/health")
    print("="*50 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8003, reload=True)