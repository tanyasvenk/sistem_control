from pydantic import BaseModel
from typing import Optional
from enum import Enum
from datetime import datetime



class StatusEnum(str, Enum):
    new = "new"
    working = "working"
    checking = "checking"
    closed = "closed"


class DefectBase(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Optional[str] = "medium"
    status: Optional[StatusEnum] = StatusEnum.new
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    project_id: Optional[int] = None
    user_id: Optional[int] = None


class DefectUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class DefectCreate(DefectBase):
    pass


class DefectRead(DefectBase):
    id: int

    model_config = {
        "from_attributes": True  # вместо orm_mode
    }


class CommentBase(BaseModel):
    text: str
    defect_id: Optional[int] = None
    user_id: Optional[int] = None


class CommentCreate(CommentBase):
    pass


class CommentRead(CommentBase):
    id: int
    date: Optional[datetime] = None

    model_config = {
        "from_attributes": True  # вместо orm_mode
    }



class HistoryBase(BaseModel):
    change: str
    defect_id: Optional[int] = None
    user_id: Optional[int] = None


class HistoryCreate(HistoryBase):
    pass


class HistoryRead(HistoryBase):
    id: int
    date: Optional[datetime] = None
    user_name: Optional[str] = None
    defect_name: Optional[str] = None
    project_name: Optional[str] = None

    model_config = {
        "from_attributes": True
    }


class AttachmentBase(BaseModel):
    path: str
    defect_id: int

class AttachmentCreate(AttachmentBase):
    type: str


class AttachmentRead(AttachmentBase):
    id: int

    model_config = {
        "from_attributes": True  # вместо orm_mode
    }


class GiveTaskRequest(BaseModel):
    user_id: int
    defect_id: int
    end_date: datetime
