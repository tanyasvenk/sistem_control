from sqlalchemy import Column, Integer, String, ForeignKey, Text, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)

    projects = relationship("ProjectAssignment", back_populates="user")
    defects = relationship("Defect", back_populates="assigned_user")
    comments = relationship("Comment", back_populates="user")
    history = relationship("History", back_populates="user")

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime, default=datetime.utcnow)

    assignments = relationship("ProjectAssignment", back_populates="project")
    defects = relationship("Defect", back_populates="project")

class ProjectAssignment(Base):
    __tablename__ = "project_assignments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    project_id = Column(Integer, ForeignKey("projects.id"))

    user = relationship("User", back_populates="projects")
    project = relationship("Project", back_populates="assignments")

class Defect(Base):
    __tablename__ = "defects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(Text)
    priority = Column(String(20), nullable=False, default="medium")
    status = Column(String(20), default="open")
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime, default=datetime.utcnow)

    project_id = Column(Integer, ForeignKey("projects.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    project = relationship("Project", back_populates="defects")
    assigned_user = relationship("User", back_populates="defects")
    attachments = relationship("Attachment", back_populates="defect")
    comments = relationship("Comment", back_populates="defect")
    history = relationship("History", back_populates="defect")

class Attachment(Base):
    __tablename__ = "attachments"

    id = Column(Integer, primary_key=True, index=True)
    path = Column(String(255), nullable=False)
    defect_id = Column(Integer, ForeignKey("defects.id"))
    type = Column(String(50), nullable=False)

    defect = relationship("Defect", back_populates="attachments")

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    date = Column(DateTime, default=datetime.utcnow)

    defect_id = Column(Integer, ForeignKey("defects.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    defect = relationship("Defect", back_populates="comments")
    user = relationship("User", back_populates="comments")

class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    change = Column(String(100), nullable=False)
    date = Column(DateTime, default=datetime.utcnow)

    defect_id = Column(Integer, ForeignKey("defects.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    defect = relationship("Defect", back_populates="history")
    user = relationship("User", back_populates="history")
