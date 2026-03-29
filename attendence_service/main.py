from fastapi import FastAPI, HTTPException, status, Query
from models import (
    Attendance, AttendanceCreate, AttendanceUpdate, 
    AttendanceBulkCreate, AttendanceStatistics
)
from service import AttendanceService
from typing import List, Optional
from datetime import datetime, date

# Create FastAPI app
app = FastAPI(
    title="Attendance Microservice",
    description="Microservice for managing student attendance in School Management System",
    version="1.0.0"
)

# Create service instance
attendance_service = AttendanceService()

# ========== Root and Health Endpoints ==========

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Attendance Microservice is running",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "GET /health": "Health check",
            "GET /attendance": "Get all attendance records",
            "GET /attendance/{id}": "Get attendance by ID",
            "GET /attendance/student/{student_id}": "Get records by student",
            "GET /attendance/course/{course_id}": "Get records by course",
            "GET /attendance/date/{date}": "Get records by date",
            "GET /attendance/course/{course_id}/date/{date}": "Get records by course and date",
            "GET /attendance/statistics/student/{student_id}": "Student statistics",
            "GET /attendance/statistics/course/{course_id}": "Course statistics",
            "GET /attendance/trend/student/{student_id}": "Student attendance trend",
            "GET /attendance/statistics/date-range": "Date range statistics",
            "POST /attendance": "Mark attendance",
            "POST /attendance/bulk": "Mark bulk attendance",
            "PUT /attendance/{id}": "Update attendance",
            "DELETE /attendance/{id}": "Delete attendance"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "attendance-service",
        "port": 8005,
        "timestamp": datetime.now().isoformat()
    }

# ========== Attendance Endpoints ==========

@app.get("/attendance", response_model=List[Attendance])
def get_all_attendance():
    """Get all attendance records"""
    return attendance_service.get_all_attendance()

@app.get("/attendance/{attendance_id}", response_model=Attendance)
def get_attendance(attendance_id: int):
    """Get attendance record by ID"""
    record = attendance_service.get_attendance_by_id(attendance_id)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Attendance record with ID {attendance_id} not found"
        )
    return record

@app.get("/attendance/student/{student_id}", response_model=List[Attendance])
def get_attendance_by_student(student_id: int):
    """Get all attendance records for a student"""
    return attendance_service.get_attendance_by_student(student_id)

@app.get("/attendance/course/{course_id}", response_model=List[Attendance])
def get_attendance_by_course(course_id: int):
    """Get all attendance records for a course"""
    return attendance_service.get_attendance_by_course(course_id)

@app.get("/attendance/date/{date_str}", response_model=List[Attendance])
def get_attendance_by_date(date_str: str):
    """Get all attendance records for a specific date"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Date must be in YYYY-MM-DD format"
        )
    return attendance_service.get_attendance_by_date(date_str)

@app.get("/attendance/course/{course_id}/date/{date_str}", response_model=List[Attendance])
def get_attendance_by_course_and_date(course_id: int, date_str: str):
    """Get attendance records for a specific course and date"""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Date must be in YYYY-MM-DD format"
        )
    return attendance_service.get_attendance_by_course_and_date(course_id, date_str)

@app.get("/attendance/student/{student_id}/course/{course_id}", response_model=List[Attendance])
def get_attendance_by_student_and_course(student_id: int, course_id: int):
    """Get all attendance records for a student in a specific course"""
    return attendance_service.get_attendance_by_student_and_course(student_id, course_id)

@app.post("/attendance", response_model=Attendance, status_code=status.HTTP_201_CREATED)
def mark_attendance(attendance: AttendanceCreate):
    """Mark attendance for a student"""
    # Validate status
    valid_statuses = ["present", "absent", "late", "excused"]
    if attendance.status.lower() not in valid_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid status. Must be one of: {valid_statuses}"
        )
    
    # Validate date if provided
    if attendance.date:
        try:
            datetime.strptime(attendance.date, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Date must be in YYYY-MM-DD format"
            )
    
    new_record = attendance_service.create_attendance(attendance)
    
    if not new_record:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Attendance already marked for this student, course, and date"
        )
    
    return new_record

@app.post("/attendance/bulk", response_model=List[Attendance], status_code=status.HTTP_201_CREATED)
def mark_bulk_attendance(bulk_data: AttendanceBulkCreate):
    """Mark attendance for multiple students at once"""
    # Validate date if provided
    if bulk_data.date:
        try:
            datetime.strptime(bulk_data.date, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Date must be in YYYY-MM-DD format"
            )
    
    created_records = attendance_service.create_bulk_attendance(
        bulk_data.course_id, bulk_data.date, bulk_data.records
    )
    
    if not created_records:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No records created. They may already exist."
        )
    
    return created_records

@app.put("/attendance/{attendance_id}", response_model=Attendance)
def update_attendance(attendance_id: int, attendance: AttendanceUpdate):
    """Update an attendance record"""
    # Validate status if provided
    if attendance.status:
        valid_statuses = ["present", "absent", "late", "excused"]
        if attendance.status.lower() not in valid_statuses:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid status. Must be one of: {valid_statuses}"
            )
    
    updated_record = attendance_service.update_attendance(attendance_id, attendance)
    
    if not updated_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Attendance record with ID {attendance_id} not found"
        )
    
    return updated_record

@app.delete("/attendance/{attendance_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_attendance(attendance_id: int):
    """Delete an attendance record"""
    success = attendance_service.delete_attendance(attendance_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Attendance record with ID {attendance_id} not found"
        )
    
    return None

# ========== Statistics Endpoints ==========

@app.get("/attendance/statistics/student/{student_id}")
def get_student_statistics(student_id: int):
    """Get attendance statistics for a student"""
    return attendance_service.get_student_statistics(student_id)

@app.get("/attendance/statistics/course/{course_id}")
def get_course_statistics(
    course_id: int,
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)")
):
    """Get attendance statistics for a course"""
    # Validate dates if provided
    if start_date:
        try:
            datetime.strptime(start_date, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Start date must be in YYYY-MM-DD format"
            )
    if end_date:
        try:
            datetime.strptime(end_date, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="End date must be in YYYY-MM-DD format"
            )
    
    return attendance_service.get_course_statistics(course_id, start_date, end_date)

@app.get("/attendance/trend/student/{student_id}")
def get_attendance_trend(
    student_id: int,
    course_id: Optional[int] = Query(None, description="Filter by course")
):
    """Get attendance trend for a student"""
    return attendance_service.get_attendance_trend(student_id, course_id)

@app.get("/attendance/statistics/date-range")
def get_date_range_statistics(
    start_date: str = Query(..., description="Start date (YYYY-MM-DD)"),
    end_date: str = Query(..., description="End date (YYYY-MM-DD)")
):
    """Get attendance statistics for a date range"""
    # Validate dates
    try:
        datetime.strptime(start_date, "%Y-%m-%d")
        datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Dates must be in YYYY-MM-DD format"
        )
    
    if start_date > end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Start date must be before or equal to end date"
        )
    
    return attendance_service.get_date_range_statistics(start_date, end_date)

# ========== Additional Utility Endpoints ==========

@app.get("/attendance/today")
def get_today_attendance():
    """Get attendance records for today"""
    today_str = date.today().isoformat()
    return attendance_service.get_attendance_by_date(today_str)

@app.get("/attendance/statistics/today")
def get_today_statistics():
    """Get attendance statistics for today"""
    today_str = date.today().isoformat()
    today_records = attendance_service.get_attendance_by_date(today_str)
    
    if not today_records:
        return {
            "date": today_str,
            "total_records": 0,
            "present": 0,
            "absent": 0,
            "late": 0,
            "excused": 0
        }
    
    present = len([r for r in today_records if r.status == "present"])
    absent = len([r for r in today_records if r.status == "absent"])
    late = len([r for r in today_records if r.status == "late"])
    excused = len([r for r in today_records if r.status == "excused"])
    
    return {
        "date": today_str,
        "total_records": len(today_records),
        "present": present,
        "absent": absent,
        "late": late,
        "excused": excused
    }

# Run the application
if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("📋 Attendance Service Starting...")
    print("="*60)
    print("📡 Port: 8005")
    print("📚 Swagger UI: http://localhost:8005/docs")
    print("🔍 Health Check: http://localhost:8005/health")
    print("\n📋 Available Endpoints:")
    print("   GET  /attendance")
    print("   GET  /attendance/{id}")
    print("   GET  /attendance/student/{student_id}")
    print("   GET  /attendance/course/{course_id}")
    print("   GET  /attendance/date/{date}")
    print("   GET  /attendance/today")
    print("   GET  /attendance/statistics/student/{student_id}")
    print("   GET  /attendance/statistics/course/{course_id}")
    print("   GET  /attendance/statistics/date-range")
    print("   GET  /attendance/statistics/today")
    print("   GET  /attendance/trend/student/{student_id}")
    print("   POST /attendance")
    print("   POST /attendance/bulk")
    print("   PUT  /attendance/{id}")
    print("   DELETE /attendance/{id}")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8005, reload=True)