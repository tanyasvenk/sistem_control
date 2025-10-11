from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.project import ProjectCreate, ProjectRead, ProjectAssignmentCreate
from app.models.project import ProjectAssignment
from app.crud import project_crud
from app.database import get_db

router = APIRouter()


@router.post("/", response_model=ProjectRead)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    return project_crud.create_project(db, project)


@router.post("/assign")
def set_user_on_project(assignment: ProjectAssignmentCreate, db: Session = Depends(get_db)):
    db_assignment = ProjectAssignment(
        user_id=assignment.user_id,
        project_id=assignment.project_id
    )
    return project_crud.set_user_on_project(db, db_assignment)


@router.get("/", response_model=list[ProjectRead])
def get_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return project_crud.get_projects(db, skip, limit)


@router.get("/{project_id}", response_model=ProjectRead)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = project_crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Проект не найден")
    return project
