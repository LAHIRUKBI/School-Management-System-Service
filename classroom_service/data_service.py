from datetime import datetime
from models import Classroom

class ClassroomMockDataService:
    def __init__(self):
        # Initialize with sample classrooms
        self.classrooms = [
            Classroom(
                id=1,
                room_number="A101",
                building="Main Building",
                capacity=40,
                grade_level=10,
                has_projector=True,
                has_ac=True,
                has_computers=False,
                description="Grade 10 Mathematics classroom",
                created_at="2023-01-15"
            ),
            Classroom(
                id=2,
                room_number="A102",
                building="Main Building",
                capacity=40,
                grade_level=9,
                has_projector=True,
                has_ac=True,
                has_computers=False,
                description="Grade 9 Science classroom",
                created_at="2023-01-15"
            ),
            Classroom(
                id=3,
                room_number="B201",
                building="Science Block",
                capacity=35,
                grade_level=11,
                has_projector=True,
                has_ac=False,
                has_computers=True,
                description="Physics laboratory with computers",
                created_at="2023-06-10"
            ),
            Classroom(
                id=4,
                room_number="B202",
                building="Science Block",
                capacity=30,
                grade_level=12,
                has_projector=True,
                has_ac=False,
                has_computers=False,
                description="Chemistry laboratory",
                created_at="2023-06-10"
            ),
            Classroom(
                id=5,
                room_number="C301",
                building="Arts Building",
                capacity=50,
                grade_level=None,
                has_projector=False,
                has_ac=True,
                has_computers=False,
                description="General purpose hall",
                created_at="2023-03-20"
            ),
            Classroom(
                id=6,
                room_number="C302",
                building="Arts Building",
                capacity=35,
                grade_level=8,
                has_projector=True,
                has_ac=True,
                has_computers=False,
                description="English language classroom",
                created_at="2023-03-20"
            ),
            Classroom(
                id=7,
                room_number="D401",
                building="IT Center",
                capacity=25,
                grade_level=None,
                has_projector=True,
                has_ac=True,
                has_computers=True,
                description="Computer Science lab with 25 workstations",
                created_at="2024-01-10"
            ),
            Classroom(
                id=8,
                room_number="D402",
                building="IT Center",
                capacity=20,
                grade_level=None,
                has_projector=True,
                has_ac=True,
                has_computers=True,
                description="Programming lab",
                created_at="2024-01-10"
            ),
            Classroom(
                id=9,
                room_number="E501",
                building="Sports Complex",
                capacity=100,
                grade_level=None,
                has_projector=False,
                has_ac=False,
                has_computers=False,
                description="Indoor sports hall",
                created_at="2023-11-05"
            ),
            Classroom(
                id=10,
                room_number="A103",
                building="Main Building",
                capacity=35,
                grade_level=7,
                has_projector=False,
                has_ac=False,
                has_computers=False,
                description="Grade 7 classroom",
                created_at="2024-01-20"
            ),
        ]
        self.next_id = 11

    def get_all_classrooms(self):
        """Get all classrooms"""
        return self.classrooms

    def get_classroom_by_id(self, classroom_id: int):
        """Get classroom by ID"""
        for classroom in self.classrooms:
            if classroom.id == classroom_id:
                return classroom
        return None

    def get_classroom_by_room_number(self, room_number: str):
        """Get classroom by room number"""
        for classroom in self.classrooms:
            if classroom.room_number.lower() == room_number.lower():
                return classroom
        return None

    def get_classrooms_by_building(self, building: str):
        """Get all classrooms in a specific building"""
        return [c for c in self.classrooms if c.building.lower() == building.lower()]

    def get_classrooms_by_grade(self, grade_level: int):
        """Get all classrooms for a specific grade"""
        return [c for c in self.classrooms if c.grade_level == grade_level]

    def get_available_classrooms(self, min_capacity: int = 0):
        """Get classrooms that meet minimum capacity"""
        return [c for c in self.classrooms if c.capacity >= min_capacity]

    def get_classrooms_with_features(self, has_projector: bool = None, has_ac: bool = None, has_computers: bool = None):
        """Get classrooms with specific features"""
        results = self.classrooms.copy()
        
        if has_projector is not None:
            results = [c for c in results if c.has_projector == has_projector]
        if has_ac is not None:
            results = [c for c in results if c.has_ac == has_ac]
        if has_computers is not None:
            results = [c for c in results if c.has_computers == has_computers]
        
        return results

    def search_classrooms(self, building: str = None, grade_level: int = None, 
                          min_capacity: int = None, has_projector: bool = None,
                          has_ac: bool = None, has_computers: bool = None):
        """Search classrooms by various criteria"""
        results = self.classrooms.copy()
        
        if building:
            results = [c for c in results if building.lower() in c.building.lower()]
        if grade_level is not None:
            results = [c for c in results if c.grade_level == grade_level]
        if min_capacity is not None:
            results = [c for c in results if c.capacity >= min_capacity]
        if has_projector is not None:
            results = [c for c in results if c.has_projector == has_projector]
        if has_ac is not None:
            results = [c for c in results if c.has_ac == has_ac]
        if has_computers is not None:
            results = [c for c in results if c.has_computers == has_computers]
        
        return results

    def create_classroom(self, classroom_data):
        """Create a new classroom"""
        # Check if room number already exists
        existing = self.get_classroom_by_room_number(classroom_data.room_number)
        if existing:
            return None
        
        new_classroom = Classroom(
            id=self.next_id,
            room_number=classroom_data.room_number,
            building=classroom_data.building,
            capacity=classroom_data.capacity,
            grade_level=classroom_data.grade_level,
            has_projector=classroom_data.has_projector,
            has_ac=classroom_data.has_ac,
            has_computers=classroom_data.has_computers,
            description=classroom_data.description,
            created_at=datetime.now().strftime("%Y-%m-%d")
        )
        self.classrooms.append(new_classroom)
        self.next_id += 1
        return new_classroom

    def update_classroom(self, classroom_id: int, classroom_data):
        """Update an existing classroom"""
        classroom = self.get_classroom_by_id(classroom_id)
        if not classroom:
            return None
        
        # Check room number uniqueness if being updated
        if classroom_data.room_number and classroom_data.room_number != classroom.room_number:
            existing = self.get_classroom_by_room_number(classroom_data.room_number)
            if existing:
                return None
            classroom.room_number = classroom_data.room_number
        
        # Update only provided fields
        if classroom_data.building is not None:
            classroom.building = classroom_data.building
        if classroom_data.capacity is not None:
            if classroom_data.capacity < 1:
                return None
            classroom.capacity = classroom_data.capacity
        if classroom_data.grade_level is not None:
            classroom.grade_level = classroom_data.grade_level
        if classroom_data.has_projector is not None:
            classroom.has_projector = classroom_data.has_projector
        if classroom_data.has_ac is not None:
            classroom.has_ac = classroom_data.has_ac
        if classroom_data.has_computers is not None:
            classroom.has_computers = classroom_data.has_computers
        if classroom_data.description is not None:
            classroom.description = classroom_data.description
        
        return classroom

    def delete_classroom(self, classroom_id: int):
        """Delete a classroom"""
        classroom = self.get_classroom_by_id(classroom_id)
        if classroom:
            self.classrooms.remove(classroom)
            return True
        return False

    def get_building_statistics(self):
        """Get classroom count grouped by building"""
        building_count = {}
        for classroom in self.classrooms:
            building = classroom.building
            building_count[building] = building_count.get(building, 0) + 1
        return building_count

    def get_total_capacity(self):
        """Get total capacity of all classrooms"""
        return sum(c.capacity for c in self.classrooms)

    def get_classroom_statistics(self):
        """Get overall classroom statistics"""
        total = len(self.classrooms)
        if total == 0:
            return {
                "total_classrooms": 0,
                "total_capacity": 0,
                "average_capacity": 0,
                "buildings": {},
                "with_projector": 0,
                "with_ac": 0,
                "with_computers": 0
            }
        
        return {
            "total_classrooms": total,
            "total_capacity": self.get_total_capacity(),
            "average_capacity": round(self.get_total_capacity() / total, 2),
            "buildings": self.get_building_statistics(),
            "with_projector": len([c for c in self.classrooms if c.has_projector]),
            "with_ac": len([c for c in self.classrooms if c.has_ac]),
            "with_computers": len([c for c in self.classrooms if c.has_computers])
        }

    def get_recent_classrooms(self, days: int = 30):
        """Get classrooms added in last X days"""
        recent_date = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        from datetime import timedelta
        cutoff_date = recent_date - timedelta(days=days)
        
        recent_classrooms = []
        for classroom in self.classrooms:
            created = datetime.strptime(classroom.created_at, "%Y-%m-%d")
            if created >= cutoff_date:
                recent_classrooms.append(classroom)
        
        return recent_classrooms
