from models import Teacher
from datetime import datetime

class TeacherMockDataService:
    def __init__(self):
        # Initialize with sample teachers
        self.teachers = [
            Teacher(
                id=1,
                first_name="Priyanka",
                last_name="Wijesinghe",
                email="priyanka.wijesinghe@school.com",
                phone="0771112233",
                specialization="Mathematics",
                qualification="BSc in Mathematics, MSc in Applied Mathematics",
                address="Colombo 07",
                joined_date="2020-01-15",
                salary=75000.00
            ),
            Teacher(
                id=2,
                first_name="Saman",
                last_name="Jayasuriya",
                email="saman.jayasuriya@school.com",
                phone="0784445566",
                specialization="Physics",
                qualification="BSc in Physics, Diploma in Education",
                address="Kandy",
                joined_date="2019-06-10",
                salary=72000.00
            ),
            Teacher(
                id=3,
                first_name="Chamari",
                last_name="Atapattu",
                email="chamari.atapattu@school.com",
                phone="0717778899",
                specialization="English",
                qualification="BA in English, MA in Linguistics",
                address="Galle",
                joined_date="2021-03-20",
                salary=68000.00
            ),
            Teacher(
                id=4,
                first_name="Ruwan",
                last_name="Perera",
                email="ruwan.perera@school.com",
                phone="0723334455",
                specialization="Computer Science",
                qualification="BSc in Computer Science, MSc in IT",
                address="Colombo 05",
                joined_date="2022-01-10",
                salary=85000.00
            ),
            Teacher(
                id=5,
                first_name="Nadeeka",
                last_name="Silva",
                email="nadeeka.silva@school.com",
                phone="0756667788",
                specialization="Chemistry",
                qualification="BSc in Chemistry, PhD in Organic Chemistry",
                address="Negombo",
                joined_date="2018-08-15",
                salary=90000.00
            ),
            Teacher(
                id=6,
                first_name="Kasun",
                last_name="Fernando",
                email="kasun.fernando@school.com",
                phone="0779990001",
                specialization="History",
                qualification="BA in History, MA in Archaeology",
                address="Kurunegala",
                joined_date="2023-01-20",
                salary=65000.00
            ),
            Teacher(
                id=7,
                first_name="Dilani",
                last_name="Rathnayake",
                email="dilani.rathnayake@school.com",
                phone="0712223334",
                specialization="Biology",
                qualification="BSc in Biology, MSc in Molecular Biology",
                address="Colombo 03",
                joined_date="2021-09-05",
                salary=78000.00
            ),
        ]
        self.next_id = 8

    def get_all_teachers(self):
        """Get all teachers"""
        return self.teachers

    def get_teacher_by_id(self, teacher_id: int):
        """Get teacher by ID"""
        for teacher in self.teachers:
            if teacher.id == teacher_id:
                return teacher
        return None

    def get_teacher_by_email(self, email: str):
        """Get teacher by email"""
        for teacher in self.teachers:
            if teacher.email.lower() == email.lower():
                return teacher
        return None

    def get_teachers_by_specialization(self, specialization: str):
        """Get teachers by specialization"""
        return [teacher for teacher in self.teachers 
                if teacher.specialization.lower() == specialization.lower()]

    def search_teachers(self, first_name: str = None, last_name: str = None, specialization: str = None):
        """Search teachers by various criteria"""
        results = self.teachers.copy()
        
        if first_name:
            results = [t for t in results if first_name.lower() in t.first_name.lower()]
        if last_name:
            results = [t for t in results if last_name.lower() in t.last_name.lower()]
        if specialization:
            results = [t for t in results if specialization.lower() in t.specialization.lower()]
        
        return results

    def create_teacher(self, teacher_data):
        """Create a new teacher"""
        # Check if email already exists
        existing = self.get_teacher_by_email(teacher_data.email)
        if existing:
            return None
        
        new_teacher = Teacher(
            id=self.next_id,
            first_name=teacher_data.first_name,
            last_name=teacher_data.last_name,
            email=teacher_data.email,
            phone=teacher_data.phone,
            specialization=teacher_data.specialization,
            qualification=teacher_data.qualification,
            address=teacher_data.address,
            joined_date=datetime.now().strftime("%Y-%m-%d"),
            salary=teacher_data.salary
        )
        self.teachers.append(new_teacher)
        self.next_id += 1
        return new_teacher

    def update_teacher(self, teacher_id: int, teacher_data):
        """Update an existing teacher"""
        teacher = self.get_teacher_by_id(teacher_id)
        if not teacher:
            return None
        
        # Check email uniqueness if email is being updated
        if teacher_data.email and teacher_data.email != teacher.email:
            existing = self.get_teacher_by_email(teacher_data.email)
            if existing:
                return None
            teacher.email = teacher_data.email
        
        # Update only provided fields
        if teacher_data.first_name is not None:
            teacher.first_name = teacher_data.first_name
        if teacher_data.last_name is not None:
            teacher.last_name = teacher_data.last_name
        if teacher_data.phone is not None:
            teacher.phone = teacher_data.phone
        if teacher_data.specialization is not None:
            teacher.specialization = teacher_data.specialization
        if teacher_data.qualification is not None:
            teacher.qualification = teacher_data.qualification
        if teacher_data.address is not None:
            teacher.address = teacher_data.address
        if teacher_data.salary is not None:
            teacher.salary = teacher_data.salary
        
        return teacher

    def delete_teacher(self, teacher_id: int):
        """Delete a teacher"""
        teacher = self.get_teacher_by_id(teacher_id)
        if teacher:
            self.teachers.remove(teacher)
            return True
        return False

    def get_teacher_count_by_specialization(self):
        """Get teacher count grouped by specialization"""
        specialization_count = {}
        for teacher in self.teachers:
            spec = teacher.specialization
            specialization_count[spec] = specialization_count.get(spec, 0) + 1
        return specialization_count

    def get_recent_teachers(self, days: int = 30):
        """Get teachers joined in last X days"""
        recent_date = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        from datetime import timedelta
        cutoff_date = recent_date - timedelta(days=days)
        
        recent_teachers = []
        for teacher in self.teachers:
            joined = datetime.strptime(teacher.joined_date, "%Y-%m-%d")
            if joined >= cutoff_date:
                recent_teachers.append(teacher)
        
        return recent_teachers

    def get_teacher_statistics(self):
        """Get overall teacher statistics"""
        total = len(self.teachers)
        if total == 0:
            return {
                "total_teachers": 0,
                "average_salary": 0,
                "highest_salary": 0,
                "lowest_salary": 0,
                "specializations": []
            }
        
        salaries = [t.salary for t in self.teachers if t.salary is not None]
        specializations = self.get_teacher_count_by_specialization()
        
        return {
            "total_teachers": total,
            "average_salary": round(sum(salaries) / len(salaries), 2) if salaries else 0,
            "highest_salary": max(salaries) if salaries else 0,
            "lowest_salary": min(salaries) if salaries else 0,
            "specializations": specializations
        }
