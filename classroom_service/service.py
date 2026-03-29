from data_service import ClassroomMockDataService

class ClassroomService:
    def __init__(self):
        self.data_service = ClassroomMockDataService()

    def get_all_classrooms(self):
        """Get all classrooms"""
        return self.data_service.get_all_classrooms()

    def get_classroom_by_id(self, classroom_id: int):
        """Get classroom by ID"""
        return self.data_service.get_classroom_by_id(classroom_id)

    def get_classroom_by_room_number(self, room_number: str):
        """Get classroom by room number"""
        return self.data_service.get_classroom_by_room_number(room_number)

    def get_classrooms_by_building(self, building: str):
        """Get classrooms by building"""
        return self.data_service.get_classrooms_by_building(building)

    def get_classrooms_by_grade(self, grade_level: int):
        """Get classrooms by grade level"""
        return self.data_service.get_classrooms_by_grade(grade_level)

    def get_available_classrooms(self, min_capacity: int = 0):
        """Get classrooms that meet minimum capacity"""
        return self.data_service.get_available_classrooms(min_capacity)

    def get_classrooms_with_features(self, has_projector: bool = None, has_ac: bool = None, has_computers: bool = None):
        """Get classrooms with specific features"""
        return self.data_service.get_classrooms_with_features(has_projector, has_ac, has_computers)

    def search_classrooms(self, building: str = None, grade_level: int = None, 
                          min_capacity: int = None, has_projector: bool = None,
                          has_ac: bool = None, has_computers: bool = None):
        """Search classrooms by various criteria"""
        return self.data_service.search_classrooms(building, grade_level, min_capacity, 
                                                    has_projector, has_ac, has_computers)

    def create_classroom(self, classroom_data):
        """Create new classroom"""
        return self.data_service.create_classroom(classroom_data)

    def update_classroom(self, classroom_id: int, classroom_data):
        """Update classroom"""
        return self.data_service.update_classroom(classroom_id, classroom_data)

    def delete_classroom(self, classroom_id: int):
        """Delete classroom"""
        return self.data_service.delete_classroom(classroom_id)

    def get_building_statistics(self):
        """Get building statistics"""
        return self.data_service.get_building_statistics()

    def get_classroom_statistics(self):
        """Get overall classroom statistics"""
        return self.data_service.get_classroom_statistics()

    def get_recent_classrooms(self, days: int = 30):
        """Get recently added classrooms"""
        return self.data_service.get_recent_classrooms(days) 
