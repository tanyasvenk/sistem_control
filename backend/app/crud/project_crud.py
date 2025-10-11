from sqlalchemy.orm import Session
from app.models.project import Project, ProjectAssignment
from app.schemas.project import ProjectCreate


def create_project(db: Session, project: ProjectCreate):
    db_project = Project(
        title = project.title,
        description = project.description
    )
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

def set_user_on_project(db: Session, project_assigment: ProjectAssignment):
    db_project_assigment = ProjectAssignment(
        user_id = project_assigment.user_id,
        project_id = project_assigment.project_id
    )
    db.add(db_project_assigment)
    db.commit()
    db.refresh(db_project_assigment)
    return db_project_assigment

def get_projects(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Project).offset(skip).limit(limit).all()

def get_project(db: Session, project_id: int):
    return db.query(Project).where(Project.id == project_id).first()

