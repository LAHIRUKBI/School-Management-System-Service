from models import Exam, ExamResult
from datetime import datetime

class ExamMockDataService:
    def __init__(self):
        # Initialize with sample exams
        self.exams = [
            Exam(
                id=1,
                name="Mathematics Midterm Examination",
                course_id=1,
                exam_date="2026-04-15",
                duration_minutes=120,
                total_marks=100,
                passing_marks=35,
                exam_type="midterm"
            ),
            Exam(
                id=2,
                name="Physics Final Examination",
                course_id=2,
                exam_date="2026-05-20",
                duration_minutes=180,
                total_marks=150,
                passing_marks=50,
                exam_type="final"
            ),
            Exam(
                id=3,
                name="English Literature Quiz 1",
                course_id=3,
                exam_date="2026-03-30",
                duration_minutes=45,
                total_marks=25,
                passing_marks=10,
                exam_type="quiz"
            ),
            Exam(
                id=4,
                name="Computer Science Programming Assignment",
                course_id=1,
                exam_date="2026-04-10",
                duration_minutes=0,
                total_marks=50,
                passing_marks=20,
                exam_type="assignment"
            ),
            Exam(
                id=5,
                name="Database Systems Midterm",
                course_id=2,
                exam_date="2026-04-05",
                duration_minutes=90,
                total_marks=75,
                passing_marks=25,
                exam_type="midterm"
            ),
            Exam(
                id=6,
                name="Web Development Final",
                course_id=3,
                exam_date="2026-06-15",
                duration_minutes=120,
                total_marks=100,
                passing_marks=40,
                exam_type="final"
            ),
        ]
        
        # Initialize with sample exam results
        self.results = [
            ExamResult(
                id=1,
                exam_id=1,
                student_id=1,
                marks_obtained=75.5,
                grade="A",
                remarks="Excellent work! Keep it up."
            ),
            ExamResult(
                id=2,
                exam_id=1,
                student_id=2,
                marks_obtained=45.0,
                grade="C",
                remarks="Needs more practice with algebra."
            ),
            ExamResult(
                id=3,
                exam_id=2,
                student_id=1,
                marks_obtained=120.0,
                grade="B",
                remarks="Good understanding of concepts."
            ),
            ExamResult(
                id=4,
                exam_id=2,
                student_id=3,
                marks_obtained=135.0,
                grade="A",
                remarks="Outstanding performance!"
            ),
            ExamResult(
                id=5,
                exam_id=3,
                student_id=1,
                marks_obtained=22.5,
                grade="A",
                remarks="Excellent vocabulary."
            ),
            ExamResult(
                id=6,
                exam_id=3,
                student_id=2,
                marks_obtained=15.0,
                grade="B",
                remarks="Good effort."
            ),
            ExamResult(
                id=7,
                exam_id=4,
                student_id=1,
                marks_obtained=45.0,
                grade="A",
                remarks="Code is well structured."
            ),
            ExamResult(
                id=8,
                exam_id=4,
                student_id=3,
                marks_obtained=38.0,
                grade="B",
                remarks="Good work, but needs comments."
            ),
            ExamResult(
                id=9,
                exam_id=5,
                student_id=2,
                marks_obtained=58.0,
                grade="B",
                remarks="Good understanding of SQL."
            ),
            ExamResult(
                id=10,
                exam_id=5,
                student_id=4,
                marks_obtained=62.0,
                grade="B",
                remarks="Well done."
            ),
            ExamResult(
                id=11,
                exam_id=6,
                student_id=1,
                marks_obtained=85.0,
                grade="A",
                remarks="Excellent project!"
            ),
        ]
        
        self.next_exam_id = 7
        self.next_result_id = 12

    # ========== Exam Methods ==========
    
    def get_all_exams(self):
        """Get all exams"""
        return self.exams

    def get_exam_by_id(self, exam_id: int):
        """Get exam by ID"""
        for exam in self.exams:
            if exam.id == exam_id:
                return exam
        return None

    def get_exams_by_course(self, course_id: int):
        """Get all exams for a specific course"""
        return [exam for exam in self.exams if exam.course_id == course_id]

    def get_exams_by_type(self, exam_type: str):
        """Get all exams of a specific type"""
        return [exam for exam in self.exams if exam.exam_type == exam_type]

    def get_upcoming_exams(self):
        """Get upcoming exams (today or future)"""
        today = datetime.now().strftime("%Y-%m-%d")
        return [exam for exam in self.exams if exam.exam_date >= today]

    def get_past_exams(self):
        """Get past exams"""
        today = datetime.now().strftime("%Y-%m-%d")
        return [exam for exam in self.exams if exam.exam_date < today]

    def create_exam(self, exam_data):
        """Create a new exam"""
        new_exam = Exam(
            id=self.next_exam_id,
            name=exam_data.name,
            course_id=exam_data.course_id,
            exam_date=exam_data.exam_date,
            duration_minutes=exam_data.duration_minutes,
            total_marks=exam_data.total_marks,
            passing_marks=exam_data.passing_marks,
            exam_type=exam_data.exam_type
        )
        self.exams.append(new_exam)
        self.next_exam_id += 1
        return new_exam

    def update_exam(self, exam_id: int, exam_data):
        """Update an existing exam"""
        exam = self.get_exam_by_id(exam_id)
        if not exam:
            return None
        
        # Update only provided fields
        if exam_data.name is not None:
            exam.name = exam_data.name
        if exam_data.exam_date is not None:
            exam.exam_date = exam_data.exam_date
        if exam_data.duration_minutes is not None:
            exam.duration_minutes = exam_data.duration_minutes
        if exam_data.total_marks is not None:
            exam.total_marks = exam_data.total_marks
        if exam_data.passing_marks is not None:
            exam.passing_marks = exam_data.passing_marks
        if exam_data.exam_type is not None:
            exam.exam_type = exam_data.exam_type
        
        return exam

    def delete_exam(self, exam_id: int):
        """Delete an exam and all its results"""
        exam = self.get_exam_by_id(exam_id)
        if not exam:
            return False
        
        # Remove the exam
        self.exams.remove(exam)
        
        # Remove all results for this exam
        self.results = [r for r in self.results if r.exam_id != exam_id]
        
        return True

    # ========== Exam Result Methods ==========
    
    def _calculate_grade(self, marks_obtained: float, exam_id: int):
        """Calculate grade based on marks obtained"""
        exam = self.get_exam_by_id(exam_id)
        if not exam:
            return "N/A"
        
        percentage = (marks_obtained / exam.total_marks) * 100
        
        if percentage >= 75:
            return "A"
        elif percentage >= 65:
            return "B"
        elif percentage >= 55:
            return "C"
        elif percentage >= 40:
            return "S"
        else:
            return "F"

    def get_all_results(self):
        """Get all exam results"""
        return self.results

    def get_result_by_id(self, result_id: int):
        """Get result by ID"""
        for result in self.results:
            if result.id == result_id:
                return result
        return None

    def get_results_by_exam(self, exam_id: int):
        """Get all results for a specific exam"""
        return [result for result in self.results if result.exam_id == exam_id]

    def get_results_by_student(self, student_id: int):
        """Get all results for a specific student"""
        return [result for result in self.results if result.student_id == student_id]

    def get_results_by_course(self, course_id: int):
        """Get all results for a specific course"""
        # First get all exams for this course
        course_exams = self.get_exams_by_course(course_id)
        exam_ids = [exam.id for exam in course_exams]
        
        # Then get results for those exams
        return [result for result in self.results if result.exam_id in exam_ids]

    def create_result(self, result_data):
        """Create a new exam result"""
        # Check if exam exists
        exam = self.get_exam_by_id(result_data.exam_id)
        if not exam:
            return None
        
        # Calculate grade
        grade = self._calculate_grade(result_data.marks_obtained, result_data.exam_id)
        
        new_result = ExamResult(
            id=self.next_result_id,
            exam_id=result_data.exam_id,
            student_id=result_data.student_id,
            marks_obtained=result_data.marks_obtained,
            grade=grade,
            remarks=result_data.remarks
        )
        self.results.append(new_result)
        self.next_result_id += 1
        return new_result

    def update_result(self, result_id: int, result_data):
        """Update an existing result"""
        result = self.get_result_by_id(result_id)
        if not result:
            return None
        
        # Update only provided fields
        if result_data.marks_obtained is not None:
            result.marks_obtained = result_data.marks_obtained
            # Recalculate grade if marks changed
            result.grade = self._calculate_grade(result.marks_obtained, result.exam_id)
        
        if result_data.remarks is not None:
            result.remarks = result_data.remarks
        
        return result

    def delete_result(self, result_id: int):
        """Delete a result"""
        result = self.get_result_by_id(result_id)
        if result:
            self.results.remove(result)
            return True
        return False

    # ========== Statistics Methods ==========
    
    def get_student_summary(self, student_id: int):
        """Get summary of all results for a student"""
        student_results = self.get_results_by_student(student_id)
        
        if not student_results:
            return {
                "student_id": student_id,
                "total_exams": 0,
                "average_percentage": 0,
                "results": []
            }
        
        summary_results = []
        total_percentage = 0
        
        for result in student_results:
            exam = self.get_exam_by_id(result.exam_id)
            if exam:
                percentage = (result.marks_obtained / exam.total_marks) * 100
                summary_results.append({
                    "exam_id": exam.id,
                    "exam_name": exam.name,
                    "marks_obtained": result.marks_obtained,
                    "total_marks": exam.total_marks,
                    "percentage": round(percentage, 2),
                    "grade": result.grade
                })
                total_percentage += percentage
        
        return {
            "student_id": student_id,
            "total_exams": len(summary_results),
            "average_percentage": round(total_percentage / len(summary_results), 2),
            "results": summary_results
        }

    def get_exam_statistics(self, exam_id: int):
        """Get statistics for a specific exam"""
        exam = self.get_exam_by_id(exam_id)
        if not exam:
            return None
        
        exam_results = self.get_results_by_exam(exam_id)
        
        if not exam_results:
            return {
                "exam_id": exam_id,
                "exam_name": exam.name,
                "total_students": 0,
                "average_marks": 0,
                "highest_marks": 0,
                "lowest_marks": 0,
                "pass_rate": 0
            }
        
        marks = [r.marks_obtained for r in exam_results]
        passed = [r for r in exam_results if r.marks_obtained >= exam.passing_marks]
        
        return {
            "exam_id": exam_id,
            "exam_name": exam.name,
            "total_students": len(exam_results),
            "average_marks": round(sum(marks) / len(marks), 2),
            "highest_marks": max(marks),
            "lowest_marks": min(marks),
            "pass_rate": round((len(passed) / len(exam_results)) * 100, 2)
        }

    def get_course_statistics(self, course_id: int):
        """Get statistics for all exams in a course"""
        course_exams = self.get_exams_by_course(course_id)
        
        if not course_exams:
            return {
                "course_id": course_id,
                "total_exams": 0,
                "exams": []
            }
        
        exam_statistics = []
        for exam in course_exams:
            stats = self.get_exam_statistics(exam.id)
            if stats:
                exam_statistics.append(stats)
        
        return {
            "course_id": course_id,
            "total_exams": len(exam_statistics),
            "exams": exam_statistics
        }

    def get_student_performance_trend(self, student_id: int):
        """Get performance trend for a student (chronological)"""
        student_results = self.get_results_by_student(student_id)
        
        if not student_results:
            return {
                "student_id": student_id,
                "message": "No results found",
                "trend": []
            }
        
        trend = []
        for result in sorted(student_results, key=lambda x: x.id):
            exam = self.get_exam_by_id(result.exam_id)
            if exam:
                percentage = (result.marks_obtained / exam.total_marks) * 100
                trend.append({
                    "exam_id": exam.id,
                    "exam_name": exam.name,
                    "exam_date": exam.exam_date,
                    "percentage": round(percentage, 2),
                    "grade": result.grade
                })
        
        return {
            "student_id": student_id,
            "total_exams": len(trend),
            "trend": trend
        }
