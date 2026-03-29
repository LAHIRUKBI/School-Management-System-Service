from fastapi import FastAPI, HTTPException, status, Query
from models import Classroom, ClassroomCreate, ClassroomUpdate, ClassroomSearch
from service import ClassroomService
from typing import List, Optional
from datetime import datetime

# Create FastAPI app
app = FastAPI(
    title="Classroom Microservice",
    description="Microservice for managing classrooms in School Management System",
    version="1.0.0"
)

# Create service instance
classroom_service = ClassroomService()

# ========== Root and Health Endpoints ==========

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Classroom Microservice is running",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "GET /health": "Health check",
            "GET /classrooms": "Get all classrooms",
            "GET /classrooms/{id}": "Get classroom by ID",
            "GET /classrooms/room/{room_number}": "Get classroom by room number",
            "GET /classrooms/building/{building}": "Get classrooms by building",
            "GET /classrooms/grade/{grade_level}": "Get classrooms by grade",
            "GET /classrooms/available": "Get available classrooms",
            "GET /classrooms/features": "Get classrooms with features",
            "GET /classrooms/search": "Search classrooms",
            "GET /classrooms/statistics/buildings": "Get building statistics",
            "GET /classrooms/statistics/overall": "Get overall statistics",
            "GET /classrooms/recent/{days}": "Get recently added classrooms",
            "POST /classrooms": "Create new classroom",
            "PUT /classrooms/{id}": "Update classroom",
            "DELETE /classrooms/{id}": "Delete classroom"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "classroom-service",
        "port": 8004,
        "timestamp": datetime.now().isoformat()
    }

# ========== Classroom Endpoints ==========

@app.get("/classrooms", response_model=List[Classroom])
def get_all_classrooms():
    """Get all classrooms"""
    return classroom_service.get_all_classrooms()

@app.get("/classrooms/{classroom_id}", response_model=Classroom)
def get_classroom(classroom_id: int):
    """Get classroom by ID"""
    classroom = classroom_service.get_classroom_by_id(classroom_id)
    if not classroom:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Classroom with ID {classroom_id} not found"
        )
    return classroom

@app.get("/classrooms/room/{room_number}", response_model=Classroom)
def get_classroom_by_room_number(room_number: str):
    """Get classroom by room number"""
    classroom = classroom_service.get_classroom_by_room_number(room_number)
    if not classroom:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Classroom with room number {room_number} not found"
        )
    return classroom

@app.get("/classrooms/building/{building}", response_model=List[Classroom])
def get_classrooms_by_building(building: str):
    """Get all classrooms in a specific building"""
    classrooms = classroom_service.get_classrooms_by_building(building)
    if not classrooms:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No classrooms found in building: {building}"
        )
    return classrooms

@app.get("/classrooms/grade/{grade_level}", response_model=List[Classroom])
def get_classrooms_by_grade(grade_level: int):
    """Get all classrooms for a specific grade"""
    if grade_level < 1 or grade_level > 13:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Grade level must be between 1 and 13"
        )
    return classroom_service.get_classrooms_by_grade(grade_level)

@app.get("/classrooms/available", response_model=List[Classroom])
def get_available_classrooms(
    min_capacity: int = Query(0, description="Minimum capacity required")
):
    """Get classrooms that meet minimum capacity"""
    if min_capacity < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Minimum capacity cannot be negative"
        )
    return classroom_service.get_available_classrooms(min_capacity)

@app.get("/classrooms/features", response_model=List[Classroom])
def get_classrooms_with_features(
    has_projector: Optional[bool] = Query(None, description="Has projector"),
    has_ac: Optional[bool] = Query(None, description="Has air conditioning"),
    has_computers: Optional[bool] = Query(None, description="Has computers")
):
    """Get classrooms with specific features"""
    return classroom_service.get_classrooms_with_features(has_projector, has_ac, has_computers)

@app.get("/classrooms/search", response_model=List[Classroom])
def search_classrooms(
    building: Optional[str] = Query(None, description="Search by building"),
    grade_level: Optional[int] = Query(None, description="Search by grade level"),
    min_capacity: Optional[int] = Query(None, description="Minimum capacity"),
    has_projector: Optional[bool] = Query(None, description="Has projector"),
    has_ac: Optional[bool] = Query(None, description="Has air conditioning"),
    has_computers: Optional[bool] = Query(None, description="Has computers")
):
    """Search classrooms by various criteria"""
    if grade_level is not None and (grade_level < 1 or grade_level > 13):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Grade level must be between 1 and 13"
        )
    if min_capacity is not None and min_capacity < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Minimum capacity cannot be negative"
        )
    
    return classroom_service.search_classrooms(
        building, grade_level, min_capacity, has_projector, has_ac, has_computers
    )

@app.get("/classrooms/statistics/buildings")
def get_building_statistics():
    """Get classroom count grouped by building"""
    return classroom_service.get_building_statistics()

@app.get("/classrooms/statistics/overall")
def get_classroom_statistics():
    """Get overall classroom statistics"""
    return classroom_service.get_classroom_statistics()

@app.get("/classrooms/recent/{days}")
def get_recent_classrooms(days: int = 30):
    """Get classrooms added in the last X days"""
    if days < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Days must be a positive integer"
        )
    return classroom_service.get_recent_classrooms(days)

@app.post("/classrooms", response_model=Classroom, status_code=status.HTTP_201_CREATED)
def create_classroom(classroom: ClassroomCreate):
    """Create a new classroom"""
    # Validate capacity
    if classroom.capacity < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Capacity must be at least 1"
        )
    
    # Validate grade level if provided
    if classroom.grade_level is not None and (classroom.grade_level < 1 or classroom.grade_level > 13):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Grade level must be between 1 and 13"
        )
    
    # Validate room number format
    if not classroom.room_number or len(classroom.room_number) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Room number must be at least 2 characters"
        )
    
    # Validate building
    if not classroom.building or len(classroom.building) < 2:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Building name must be at least 2 characters"
        )
    
    new_classroom = classroom_service.create_classroom(classroom)
    
    if not new_classroom:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Classroom with room number {classroom.room_number} already exists"
        )
    
    return new_classroom

@app.put("/classrooms/{classroom_id}", response_model=Classroom)
def update_classroom(classroom_id: int, classroom: ClassroomUpdate):
    """Update an existing classroom"""
    # Validate capacity if provided
    if classroom.capacity is not None and classroom.capacity < 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Capacity must be at least 1"
        )
    
    # Validate grade level if provided
    if classroom.grade_level is not None and (classroom.grade_level < 1 or classroom.grade_level > 13):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Grade level must be between 1 and 13"
        )
    
    updated_classroom = classroom_service.update_classroom(classroom_id, classroom)
    
    if updated_classroom is None:
        # Check if classroom exists
        existing = classroom_service.get_classroom_by_id(classroom_id)
        if not existing:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Classroom with ID {classroom_id} not found"
            )
        else:
            # Classroom exists but update failed (likely due to room number conflict)
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Room number already exists"
            )
    
    return updated_classroom

@app.delete("/classrooms/{classroom_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_classroom(classroom_id: int):
    """Delete a classroom"""
    success = classroom_service.delete_classroom(classroom_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Classroom with ID {classroom_id} not found"
        )
    
    return None

# ========== Additional Utility Endpoints ==========

@app.get("/classrooms/count/total")
def get_total_classroom_count():
    """Get total number of classrooms"""
    return {"total_classrooms": len(classroom_service.get_all_classrooms())}

@app.get("/classrooms/capacity/total")
def get_total_capacity():
    """Get total capacity of all classrooms"""
    return {"total_capacity": classroom_service.get_classroom_statistics()["total_capacity"]}

# Run the application
if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("🏫 Classroom Service Starting...")
    print("="*60)
    print("📡 Port: 8004")
    print("📚 Swagger UI: http://localhost:8004/docs")
    print("🔍 Health Check: http://localhost:8004/health")
    print("\n📋 Available Endpoints:")
    print("   GET  /classrooms")
    print("   GET  /classrooms/{id}")
    print("   GET  /classrooms/room/{room_number}")
    print("   GET  /classrooms/building/{building}")
    print("   GET  /classrooms/grade/{grade_level}")
    print("   GET  /classrooms/available")
    print("   GET  /classrooms/features")
    print("   GET  /classrooms/search")
    print("   GET  /classrooms/statistics/buildings")
    print("   GET  /classrooms/statistics/overall")
    print("   GET  /classrooms/recent/{days}")
    print("   GET  /classrooms/count/total")
    print("   GET  /classrooms/capacity/total")
    print("   POST /classrooms")
    print("   PUT  /classrooms/{id}")
    print("   DELETE /classrooms/{id}")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8004, reload=True)