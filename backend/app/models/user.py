from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(20))

    projects = relationship(
        "ProjectAssignment",
        back_populates="user",
        passive_deletes=True  # важно для каскадного удаления
    )
    defects = relationship("Defect", back_populates="assigned_user")
    comments = relationship("Comment", back_populates="user")
    history = relationship("History", back_populates="user")