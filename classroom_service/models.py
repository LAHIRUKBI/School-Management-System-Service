from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class Classroom(BaseModel):
    id: int
    room_number: str
    building: str
    capacity: int
    grade_level: Optional[int] = None
    has_projector: bool = False
    has_ac: bool = False
    has_computers: bool = False
    description: Optional[str] = None
    created_at: str

class ClassroomCreate(BaseModel):
    room_number: str
    building: str
    capacity: int
    grade_level: Optional[int] = None
    has_projector: bool = False
    has_ac: bool = False
    has_computers: bool = False
    description: Optional[str] = None

class ClassroomUpdate(BaseModel):
    room_number: Optional[str] = None
    building: Optional[str] = None
    capacity: Optional[int] = None
    grade_level: Optional[int] = None
    has_projector: Optional[bool] = None
    has_ac: Optional[bool] = None
    has_computers: Optional[bool] = None
    description: Optional[str] = None

class ClassroomSearch(BaseModel):
    building: Optional[str] = None
    grade_level: Optional[int] = None
    min_capacity: Optional[int] = None
    has_projector: Optional[bool] = None
    has_ac: Optional[bool] = None
    has_computers: Optional[bool] = None
