from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class ProjectBase(BaseModel):
    title: str
    description: Optional[str] = None


class ProjectCreate(ProjectBase):
    pass

class ProjectRead(ProjectBase):
    id: int
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None

    model_config = {
        "from_attributes": True  # вместо orm_mode
    }



class ProjectAssignmentBase(BaseModel):
    user_id: int
    project_id: int


class ProjectAssignmentCreate(ProjectAssignmentBase):
    pass


class ProjectAssignmentRead(ProjectAssignmentBase):
    id: int

    model_config = {
        "from_attributes": True  # вместо orm_mode
    }