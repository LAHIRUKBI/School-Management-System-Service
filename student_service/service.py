##service.py

from data_service import StudentMockDataService

class StudentService:
    def __init__(self):
        self.data_service = StudentMockDataService()

    def get_all_students(self):
        """Get all students"""
        return self.data_service.get_all_students()

    def get_student_by_id(self, student_id: int):
        """Get student by ID"""
        return self.data_service.get_student_by_id(student_id)

    def get_student_by_email(self, email: str):
        """Get student by email"""
        return self.data_service.get_student_by_email(email)

    def get_students_by_grade(self, grade: int):
        """Get students by grade"""
        return self.data_service.get_students_by_grade(grade)

    def search_students(self, first_name: str = None, last_name: str = None, grade: int = None):
        """Search students"""
        return self.data_service.search_students(first_name, last_name, grade)

    def create_student(self, student_data):
        """Create new student"""
        return self.data_service.create_student(student_data)

    def update_student(self, student_id: int, student_data):
        """Update student"""
        return self.data_service.update_student(student_id, student_data)

    def delete_student(self, student_id: int):
        """Delete student"""
        return self.data_service.delete_student(student_id)

    def get_student_count_by_grade(self):
        """Get student count by grade"""
        return self.data_service.get_student_count_by_grade()

    def get_recent_students(self, days: int = 30):
        """Get recently enrolled students"""
        return self.data_service.get_recent_students(days)
