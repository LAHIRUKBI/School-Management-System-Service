from data_service import AttendanceMockDataService

class AttendanceService:
    def __init__(self):
        self.data_service = AttendanceMockDataService()

    def get_all_attendance(self):
        """Get all attendance records"""
        return self.data_service.get_all_attendance()

    def get_attendance_by_id(self, attendance_id: int):
        """Get attendance record by ID"""
        return self.data_service.get_attendance_by_id(attendance_id)

    def get_attendance_by_student(self, student_id: int):
        """Get attendance records for a student"""
        return self.data_service.get_attendance_by_student(student_id)

    def get_attendance_by_course(self, course_id: int):
        """Get attendance records for a course"""
        return self.data_service.get_attendance_by_course(course_id)

    def get_attendance_by_date(self, attendance_date: str):
        """Get attendance records for a date"""
        return self.data_service.get_attendance_by_date(attendance_date)

    def get_attendance_by_course_and_date(self, course_id: int, attendance_date: str):
        """Get attendance records for a course and date"""
        return self.data_service.get_attendance_by_course_and_date(course_id, attendance_date)

    def get_attendance_by_student_and_course(self, student_id: int, course_id: int):
        """Get attendance records for a student in a course"""
        return self.data_service.get_attendance_by_student_and_course(student_id, course_id)

    def create_attendance(self, attendance_data):
        """Create new attendance record"""
        return self.data_service.create_attendance(attendance_data)

    def create_bulk_attendance(self, course_id: int, date_str: str, records):
        """Create multiple attendance records"""
        return self.data_service.create_bulk_attendance(course_id, date_str, records)

    def update_attendance(self, attendance_id: int, attendance_data):
        """Update attendance record"""
        return self.data_service.update_attendance(attendance_id, attendance_data)

    def delete_attendance(self, attendance_id: int):
        """Delete attendance record"""
        return self.data_service.delete_attendance(attendance_id)

    def get_student_statistics(self, student_id: int):
        """Get attendance statistics for a student"""
        return self.data_service.get_student_statistics(student_id)

    def get_course_statistics(self, course_id: int, start_date: str = None, end_date: str = None):
        """Get attendance statistics for a course"""
        return self.data_service.get_course_statistics(course_id, start_date, end_date)

    def get_attendance_trend(self, student_id: int, course_id: int = None):
        """Get attendance trend for a student"""
        return self.data_service.get_attendance_trend(student_id, course_id)

    def get_date_range_statistics(self, start_date: str, end_date: str):
        """Get attendance statistics for a date range"""
        return self.data_service.get_date_range_statistics(start_date, end_date)