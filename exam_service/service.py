from data_service import ExamMockDataService

class ExamService:
    def __init__(self):
        self.data_service = ExamMockDataService()

    # ========== Exam Methods ==========
    
    def get_all_exams(self):
        """Get all exams"""
        return self.data_service.get_all_exams()

    def get_exam_by_id(self, exam_id: int):
        """Get exam by ID"""
        return self.data_service.get_exam_by_id(exam_id)

    def get_exams_by_course(self, course_id: int):
        """Get exams by course ID"""
        return self.data_service.get_exams_by_course(course_id)

    def get_exams_by_type(self, exam_type: str):
        """Get exams by type"""
        return self.data_service.get_exams_by_type(exam_type)

    def get_upcoming_exams(self):
        """Get upcoming exams"""
        return self.data_service.get_upcoming_exams()

    def get_past_exams(self):
        """Get past exams"""
        return self.data_service.get_past_exams()

    def create_exam(self, exam_data):
        """Create new exam"""
        return self.data_service.create_exam(exam_data)

    def update_exam(self, exam_id: int, exam_data):
        """Update exam"""
        return self.data_service.update_exam(exam_id, exam_data)

    def delete_exam(self, exam_id: int):
        """Delete exam"""
        return self.data_service.delete_exam(exam_id)

    # ========== Exam Result Methods ==========
    
    def get_all_results(self):
        """Get all exam results"""
        return self.data_service.get_all_results()

    def get_result_by_id(self, result_id: int):
        """Get result by ID"""
        return self.data_service.get_result_by_id(result_id)

    def get_results_by_exam(self, exam_id: int):
        """Get results by exam ID"""
        return self.data_service.get_results_by_exam(exam_id)

    def get_results_by_student(self, student_id: int):
        """Get results by student ID"""
        return self.data_service.get_results_by_student(student_id)

    def get_results_by_course(self, course_id: int):
        """Get results by course ID"""
        return self.data_service.get_results_by_course(course_id)

    def create_result(self, result_data):
        """Create new exam result"""
        return self.data_service.create_result(result_data)

    def update_result(self, result_id: int, result_data):
        """Update exam result"""
        return self.data_service.update_result(result_id, result_data)

    def delete_result(self, result_id: int):
        """Delete exam result"""
        return self.data_service.delete_result(result_id)

    # ========== Statistics Methods ==========
    
    def get_student_summary(self, student_id: int):
        """Get student exam summary"""
        return self.data_service.get_student_summary(student_id)

    def get_exam_statistics(self, exam_id: int):
        """Get exam statistics"""
        return self.data_service.get_exam_statistics(exam_id)

    def get_course_statistics(self, course_id: int):
        """Get course statistics"""
        return self.data_service.get_course_statistics(course_id)

    def get_student_performance_trend(self, student_id: int):
        """Get student performance trend"""
        return self.data_service.get_student_performance_trend(student_id)
