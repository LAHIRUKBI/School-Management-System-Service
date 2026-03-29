from data_service import TeacherMockDataService

class TeacherService:
    def __init__(self):
        self.data_service = TeacherMockDataService()

    def get_all_teachers(self):
        """Get all teachers"""
        return self.data_service.get_all_teachers()

    def get_teacher_by_id(self, teacher_id: int):
        """Get teacher by ID"""
        return self.data_service.get_teacher_by_id(teacher_id)

    def get_teacher_by_email(self, email: str):
        """Get teacher by email"""
        return self.data_service.get_teacher_by_email(email)

    def get_teachers_by_specialization(self, specialization: str):
        """Get teachers by specialization"""
        return self.data_service.get_teachers_by_specialization(specialization)

    def search_teachers(self, first_name: str = None, last_name: str = None, specialization: str = None):
        """Search teachers"""
        return self.data_service.search_teachers(first_name, last_name, specialization)

    def create_teacher(self, teacher_data):
        """Create new teacher"""
        return self.data_service.create_teacher(teacher_data)

    def update_teacher(self, teacher_id: int, teacher_data):
        """Update teacher"""
        return self.data_service.update_teacher(teacher_id, teacher_data)

    def delete_teacher(self, teacher_id: int):
        """Delete teacher"""
        return self.data_service.delete_teacher(teacher_id)

    def get_teacher_count_by_specialization(self):
        """Get teacher count by specialization"""
        return self.data_service.get_teacher_count_by_specialization()

    def get_recent_teachers(self, days: int = 30):
        """Get recently joined teachers"""
        return self.data_service.get_recent_teachers(days)

    def get_teacher_statistics(self):
        """Get overall teacher statistics"""
        return self.data_service.get_teacher_statistics()
