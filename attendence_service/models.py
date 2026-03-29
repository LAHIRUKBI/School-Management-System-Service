
from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime

class Attendance(BaseModel):
    id: int
    student_id: int
    course_id: int
    date: str
    status: str  # present, absent, late, excused
    marked_by: Optional[int] = None
    remarks: Optional[str] = None
    marked_at: str

class AttendanceCreate(BaseModel):
    student_id: int
    course_id: int
    date: Optional[str] = None
    status: str
    marked_by: Optional[int] = None
    remarks: Optional[str] = None

class AttendanceUpdate(BaseModel):
    status: Optional[str] = None
    remarks: Optional[str] = None

class AttendanceBulkCreate(BaseModel):
    course_id: int
    date: Optional[str] = None
    records: List[AttendanceCreate]

class AttendanceStatistics(BaseModel):
    student_id: int
    total_days: int
    present: int
    absent: int
    late: int
    excused: int
    attendance_percentage: float

class CourseAttendanceStatistics(BaseModel):
    course_id: int
    total_students: int
    average_attendance: float
    date_range: dict