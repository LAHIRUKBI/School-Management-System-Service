from models import Attendance
from datetime import datetime, date, timedelta

class AttendanceMockDataService:
    def __init__(self):
        today = date.today().isoformat()
        yesterday = (date.today() - timedelta(days=1)).isoformat()
        two_days_ago = (date.today() - timedelta(days=2)).isoformat()
        
        # Initialize with sample attendance records
        self.attendance_records = [
            Attendance(
                id=1,
                student_id=1,
                course_id=1,
                date=today,
                status="present",
                marked_by=1,
                remarks="On time",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=2,
                student_id=2,
                course_id=1,
                date=today,
                status="absent",
                marked_by=1,
                remarks="Sick leave",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=3,
                student_id=3,
                course_id=2,
                date=today,
                status="late",
                marked_by=2,
                remarks="Traffic jam",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=4,
                student_id=1,
                course_id=2,
                date=yesterday,
                status="present",
                marked_by=2,
                remarks="Good participation",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=5,
                student_id=2,
                course_id=2,
                date=yesterday,
                status="present",
                marked_by=2,
                remarks="",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=6,
                student_id=4,
                course_id=1,
                date=yesterday,
                status="present",
                marked_by=1,
                remarks="",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=7,
                student_id=1,
                course_id=3,
                date=two_days_ago,
                status="present",
                marked_by=3,
                remarks="Excellent",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=8,
                student_id=3,
                course_id=3,
                date=two_days_ago,
                status="excused",
                marked_by=3,
                remarks="Medical appointment",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=9,
                student_id=2,
                course_id=3,
                date=two_days_ago,
                status="absent",
                marked_by=3,
                remarks="No reason",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=10,
                student_id=4,
                course_id=2,
                date=two_days_ago,
                status="late",
                marked_by=2,
                remarks="Bus late",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=11,
                student_id=5,
                course_id=1,
                date=today,
                status="present",
                marked_by=1,
                remarks="",
                marked_at=datetime.now().isoformat()
            ),
            Attendance(
                id=12,
                student_id=5,
                course_id=2,
                date=yesterday,
                status="present",
                marked_by=2,
                remarks="",
                marked_at=datetime.now().isoformat()
            ),
        ]
        self.next_id = 13

    def get_all_attendance(self):
        """Get all attendance records"""
        return self.attendance_records

    def get_attendance_by_id(self, attendance_id: int):
        """Get attendance record by ID"""
        for record in self.attendance_records:
            if record.id == attendance_id:
                return record
        return None

    def get_attendance_by_student(self, student_id: int):
        """Get all attendance records for a student"""
        return [r for r in self.attendance_records if r.student_id == student_id]

    def get_attendance_by_course(self, course_id: int):
        """Get all attendance records for a course"""
        return [r for r in self.attendance_records if r.course_id == course_id]

    def get_attendance_by_date(self, attendance_date: str):
        """Get all attendance records for a specific date"""
        return [r for r in self.attendance_records if r.date == attendance_date]

    def get_attendance_by_course_and_date(self, course_id: int, attendance_date: str):
        """Get attendance records for a specific course and date"""
        return [r for r in self.attendance_records 
                if r.course_id == course_id and r.date == attendance_date]

    def get_attendance_by_student_and_course(self, student_id: int, course_id: int):
        """Get all attendance records for a student in a specific course"""
        return [r for r in self.attendance_records 
                if r.student_id == student_id and r.course_id == course_id]

    def create_attendance(self, attendance_data):
        """Create a new attendance record"""
        # Set date to today if not provided
        if not attendance_data.date:
            attendance_data.date = date.today().isoformat()
        
        # Check if record already exists for this student, course, and date
        existing = self.get_attendance_by_course_and_date(
            attendance_data.course_id, attendance_data.date
        )
        for record in existing:
            if record.student_id == attendance_data.student_id:
                return None  # Already marked
        
        new_attendance = Attendance(
            id=self.next_id,
            student_id=attendance_data.student_id,
            course_id=attendance_data.course_id,
            date=attendance_data.date,
            status=attendance_data.status,
            marked_by=attendance_data.marked_by,
            remarks=attendance_data.remarks,
            marked_at=datetime.now().isoformat()
        )
        self.attendance_records.append(new_attendance)
        self.next_id += 1
        return new_attendance

    def create_bulk_attendance(self, course_id: int, date_str: str, records):
        """Create multiple attendance records at once"""
        if not date_str:
            date_str = date.today().isoformat()
        
        created_records = []
        for record_data in records:
            record_data.course_id = course_id
            record_data.date = date_str
            
            # Check for duplicates
            existing = self.get_attendance_by_course_and_date(course_id, date_str)
            duplicate = False
            for existing_record in existing:
                if existing_record.student_id == record_data.student_id:
                    duplicate = True
                    break
            
            if not duplicate:
                new_record = self.create_attendance(record_data)
                if new_record:
                    created_records.append(new_record)
        
        return created_records

    def update_attendance(self, attendance_id: int, attendance_data):
        """Update an existing attendance record"""
        record = self.get_attendance_by_id(attendance_id)
        if not record:
            return None
        
        if attendance_data.status is not None:
            record.status = attendance_data.status
        if attendance_data.remarks is not None:
            record.remarks = attendance_data.remarks
        
        return record

    def delete_attendance(self, attendance_id: int):
        """Delete an attendance record"""
        record = self.get_attendance_by_id(attendance_id)
        if record:
            self.attendance_records.remove(record)
            return True
        return False

    def get_student_statistics(self, student_id: int):
        """Get attendance statistics for a student"""
        student_records = self.get_attendance_by_student(student_id)
        total = len(student_records)
        
        if total == 0:
            return {
                "student_id": student_id,
                "total_days": 0,
                "present": 0,
                "absent": 0,
                "late": 0,
                "excused": 0,
                "attendance_percentage": 0
            }
        
        present = len([r for r in student_records if r.status == "present"])
        absent = len([r for r in student_records if r.status == "absent"])
        late = len([r for r in student_records if r.status == "late"])
        excused = len([r for r in student_records if r.status == "excused"])
        
        # Percentage calculation: present and late are considered as attended
        attended = present + late
        attendance_percentage = round((attended / total) * 100, 2)
        
        return {
            "student_id": student_id,
            "total_days": total,
            "present": present,
            "absent": absent,
            "late": late,
            "excused": excused,
            "attendance_percentage": attendance_percentage
        }

    def get_course_statistics(self, course_id: int, start_date: str = None, end_date: str = None):
        """Get attendance statistics for a course"""
        course_records = self.get_attendance_by_course(course_id)
        
        # Filter by date range if provided
        if start_date:
            course_records = [r for r in course_records if r.date >= start_date]
        if end_date:
            course_records = [r for r in course_records if r.date <= end_date]
        
        if not course_records:
            return {
                "course_id": course_id,
                "total_records": 0,
                "average_attendance": 0,
                "date_range": {"start": start_date or "N/A", "end": end_date or "N/A"}
            }
        
        # Group by student
        students = {}
        for record in course_records:
            if record.student_id not in students:
                students[record.student_id] = {"total": 0, "present": 0, "late": 0}
            students[record.student_id]["total"] += 1
            if record.status == "present":
                students[record.student_id]["present"] += 1
            elif record.status == "late":
                students[record.student_id]["late"] += 1
        
        # Calculate average attendance percentage
        total_percentage = 0
        for student_id, stats in students.items():
            attended = stats["present"] + stats["late"]
            percentage = (attended / stats["total"]) * 100
            total_percentage += percentage
        
        average_attendance = round(total_percentage / len(students), 2) if students else 0
        
        return {
            "course_id": course_id,
            "total_students": len(students),
            "total_records": len(course_records),
            "average_attendance": average_attendance,
            "date_range": {"start": start_date or "N/A", "end": end_date or "N/A"}
        }

    def get_attendance_trend(self, student_id: int, course_id: int = None):
        """Get attendance trend over time for a student"""
        if course_id:
            records = self.get_attendance_by_student_and_course(student_id, course_id)
        else:
            records = self.get_attendance_by_student(student_id)
        
        # Sort by date
        records.sort(key=lambda x: x.date)
        
        trend = []
        for record in records:
            trend.append({
                "date": record.date,
                "status": record.status,
                "course_id": record.course_id
            })
        
        return {
            "student_id": student_id,
            "course_id": course_id,
            "total_records": len(trend),
            "trend": trend
        }

    def get_date_range_statistics(self, start_date: str, end_date: str):
        """Get attendance statistics for a date range"""
        records = [r for r in self.attendance_records if start_date <= r.date <= end_date]
        
        if not records:
            return {
                "start_date": start_date,
                "end_date": end_date,
                "total_records": 0,
                "present": 0,
                "absent": 0,
                "late": 0,
                "excused": 0
            }
        
        present = len([r for r in records if r.status == "present"])
        absent = len([r for r in records if r.status == "absent"])
        late = len([r for r in records if r.status == "late"])
        excused = len([r for r in records if r.status == "excused"])
        
        return {
            "start_date": start_date,
            "end_date": end_date,
            "total_records": len(records),
            "present": present,
            "absent": absent,
            "late": late,
            "excused": excused
        }