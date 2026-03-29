from models import Student
from datetime import datetime

class StudentMockDataService:
    def __init__(self):
        # Initialize with sample students
        self.students = [
            Student(
                id=1,
                first_name="Kamal",
                last_name="Perera",
                email="kamal.perera@school.com",
                phone="0771234567",
                date_of_birth="2010-05-15",
                grade=10,
                address="Colombo 05",
                enrolled_date="2024-01-15"
            ),
            Student(
                id=2,
                first_name="Nimal",
                last_name="Silva",
                email="nimal.silva@school.com",
                phone="0787654321",
                date_of_birth="2011-08-22",
                grade=9,
                address="Kandy",
                enrolled_date="2024-01-15"
            ),
            Student(
                id=3,
                first_name="Sunil",
                last_name="Fernando",
                email="sunil.fernando@school.com",
                phone="0712345678",
                date_of_birth="2009-12-10",
                grade=11,
                address="Galle",
                enrolled_date="2023-06-10"
            ),
            Student(
                id=4,
                first_name="Amali",
                last_name="Weerasinghe",
                email="amali.weerasinghe@school.com",
                phone="0723456789",
                date_of_birth="2010-03-18",
                grade=10,
                address="Colombo 07",
                enrolled_date="2024-01-15"
            ),
            Student(
                id=5,
                first_name="Chamari",
                last_name="Jayasuriya",
                email="chamari.jayasuriya@school.com",
                phone="0756789123",
                date_of_birth="2008-11-25",
                grade=12,
                address="Negombo",
                enrolled_date="2023-01-20"
            ),
            Student(
                id=6,
                first_name="Nuwan",
                last_name="Bandara",
                email="nuwan.bandara@school.com",
                phone="0778889990",
                date_of_birth="2012-07-30",
                grade=8,
                address="Kurunegala",
                enrolled_date="2024-01-15"
            ),
        ]
        self.next_id = 7

    def get_all_students(self):
        """Get all students"""
        return self.students

    def get_student_by_id(self, student_id: int):
        """Get student by ID"""
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def get_student_by_email(self, email: str):
        """Get student by email"""
        for student in self.students:
            if student.email.lower() == email.lower():
                return student
        return None

    def get_students_by_grade(self, grade: int):
        """Get all students in a specific grade"""
        return [student for student in self.students if student.grade == grade]

    def search_students(self, first_name: str = None, last_name: str = None, grade: int = None):
        """Search students by various criteria"""
        results = self.students.copy()
        
        if first_name:
            results = [s for s in results if first_name.lower() in s.first_name.lower()]
        if last_name:
            results = [s for s in results if last_name.lower() in s.last_name.lower()]
        if grade:
            results = [s for s in results if s.grade == grade]
        
        return results

    def create_student(self, student_data):
        """Create a new student"""
        # Check if email already exists
        existing = self.get_student_by_email(student_data.email)
        if existing:
            return None
        
        new_student = Student(
            id=self.next_id,
            first_name=student_data.first_name,
            last_name=student_data.last_name,
            email=student_data.email,
            phone=student_data.phone,
            date_of_birth=student_data.date_of_birth,
            grade=student_data.grade,
            address=student_data.address,
            enrolled_date=datetime.now().strftime("%Y-%m-%d")
        )
        self.students.append(new_student)
        self.next_id += 1
        return new_student

    def update_student(self, student_id: int, student_data):
        """Update an existing student"""
        student = self.get_student_by_id(student_id)
        if not student:
            return None
        
        # Check email uniqueness if email is being updated
        if student_data.email and student_data.email != student.email:
            existing = self.get_student_by_email(student_data.email)
            if existing:
                return None
            student.email = student_data.email
        
        # Update only provided fields
        if student_data.first_name is not None:
            student.first_name = student_data.first_name
        if student_data.last_name is not None:
            student.last_name = student_data.last_name
        if student_data.phone is not None:
            student.phone = student_data.phone
        if student_data.grade is not None:
            student.grade = student_data.grade
        if student_data.address is not None:
            student.address = student_data.address
        
        return student

    def delete_student(self, student_id: int):
        """Delete a student"""
        student = self.get_student_by_id(student_id)
        if student:
            self.students.remove(student)
            return True
        return False

    def get_student_count_by_grade(self):
        """Get student count grouped by grade"""
        grade_count = {}
        for student in self.students:
            grade = student.grade
            grade_count[grade] = grade_count.get(grade, 0) + 1
        return grade_count

    def get_recent_students(self, days: int = 30):
        """Get students enrolled in last X days"""
        from datetime import datetime, timedelta
        
        recent_date = datetime.now() - timedelta(days=days)
        recent_students = []
        
        for student in self.students:
            enrolled = datetime.strptime(student.enrolled_date, "%Y-%m-%d")
            if enrolled >= recent_date:
                recent_students.append(student)
        
        return recent_students
