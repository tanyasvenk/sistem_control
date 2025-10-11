from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.defect import (
    DefectCreate,
    DefectUpdate,
    DefectRead,
    CommentCreate,
    AttachmentCreate,
    GiveTaskRequest,
    CommentRead,
    AttachmentRead,
    HistoryRead
)
from app.crud import defect_crud
from app.database import get_db
from app.crud.defect_crud import get_history
from app.schemas.defect import HistoryRead

router = APIRouter()


@router.post("/", response_model=DefectRead)
def create_defect(defect: DefectCreate, db: Session = Depends(get_db), current_user_id: int = 1):
    return defect_crud.create_defect(db, defect, user_id=current_user_id)



@router.put("/{defect_id}", response_model=DefectRead)
def update_defect(defect_id: int, defect: DefectUpdate, db: Session = Depends(get_db), current_user_id: int = 1):
    updated = defect_crud.update_defect(db, defect_id, defect, user_id=current_user_id)
    if not updated:
        raise HTTPException(status_code=404, detail="Дефект не найден")
    return updated


@router.post("/{defect_id}/assign")
def give_task(defect_id: int, data: GiveTaskRequest, db: Session = Depends(get_db), current_user_id: int = 1):
    result = defect_crud.give_task(
        db,
        user_id=data.user_id,
        defect_id=defect_id,
        end_date=data.end_date,
        assigned_by_user_id=current_user_id
    )
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result




@router.get("/", response_model=list[DefectRead])
def get_defects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return defect_crud.get_defects(db, skip, limit)


@router.get("/user/{user_id}", response_model=list[DefectRead])
def get_user_defects(user_id: int, db: Session = Depends(get_db)):
    return defect_crud.get_user_defects(db, user_id)


@router.post("/comment", response_model=CommentRead)
def create_comment_endpoint(comment: CommentCreate, db: Session = Depends(get_db)):
    return defect_crud.create_comment(db, comment)


@router.post("/attachment", response_model=AttachmentRead)
def create_attachment(attachment: AttachmentCreate, db: Session = Depends(get_db)):
    return defect_crud.create_attachment(db, attachment)



@router.get("/history", response_model=list[HistoryRead])
def read_history(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    histories = get_history(db, skip=skip, limit=limit)
    result = []
    for h in histories:
        result.append(
            HistoryRead(
                id=h.id,
                change=h.change,
                defect_id=h.defect_id,
                user_id=h.user_id,
                date=h.date,
                user_name=h.user.username if h.user else None,
                defect_name=h.defect.title if h.defect else None,
                project_name=h.defect.project.title if h.defect and h.defect.project else None
            )
        )
    return result
