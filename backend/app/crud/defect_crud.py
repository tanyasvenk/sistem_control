from datetime import datetime
from sqlalchemy.orm import Session, joinedload
from app.models.user import User
from app.models.defect import Defect, History, Comment, Attachment
from app.schemas.defect import DefectCreate, DefectUpdate, CommentCreate, AttachmentCreate


def create_defect(db: Session, defect: DefectCreate, user_id: int):
    db_defect = Defect(
        title=defect.title,
        description=defect.description,
        project_id=defect.project_id,
    )
    db.add(db_defect)
    db.flush()

    history_entry = History(
        defect_id=db_defect.id,
        change="Добавлен новый дефект",
        date=datetime.utcnow(),
        user_id=user_id
    )
    db.add(history_entry)

    db.commit()
    db.refresh(db_defect)
    return db_defect

def update_defect(db: Session, defect_id: int, defect_data: DefectUpdate, user_id: int):
    db_defect = db.query(Defect).filter(Defect.id == defect_id).first()
    if not db_defect:
        return None

    update_data = defect_data.dict(exclude_unset=True)

    # Проверяем, изменился ли статус на "closed"
    status_changed_to_closed = (
            "status" in update_data
            and update_data["status"] == "closed"
            and db_defect.status != "closed"
    )

    # Обновляем поля дефекта
    for key, value in update_data.items():
        setattr(db_defect, key, value)

    # Создаём запись в истории, если закрыли дефект
    if status_changed_to_closed:
        history_entry = History(
            defect_id=db_defect.id,
            change="Закрытие дефекта",
            date=datetime.utcnow(),
            user_id=user_id
        )
        db.add(history_entry)

    db.commit()
    db.refresh(db_defect)

    return db_defect

def get_user_defects(db: Session, user_id: int):
    return db.query(Defect).filter(Defect.user_id == user_id).all()

def get_defects(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Defect).offset(skip).limit(limit).all()

def create_comment(db: Session, comment: CommentCreate):
    db_comment = Comment(
        text=comment.text,
        defect_id=comment.defect_id,
        user_id=comment.user_id
    )
    db.add(db_comment)
    db.flush()  # чтобы получить id комментария, если нужно

    history_entry = History(
        defect_id=comment.defect_id,
        change=f"Добавлен комментарий: {comment.text}",
        date=datetime.utcnow(),
        user_id=comment.user_id
    )
    db.add(history_entry)

    db.commit()
    db.refresh(db_comment)

    return db_comment

def create_attachment(db: Session, attachment: AttachmentCreate):
    db_attachment = Attachment(
        path=attachment.path,
        defect_id=attachment.defect_id,
        type = attachment.type
    )
    db.add(db_attachment)
    db.commit()
    db.refresh(db_attachment)
    return db_attachment


def give_task(db: Session, user_id: int, defect_id: int, end_date: datetime, assigned_by_user_id: int):
    db_defect = db.query(Defect).filter(Defect.id == defect_id).first()
    if not db_defect:
        return {"error": "Дефект не найден"}

    if db_defect.status == "closed":
        return {"error": "Нельзя назначить исполнителя для закрытого дефекта"}

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"error": "Пользователь не найден"}

    db_defect.user_id = user_id
    db_defect.start_date = datetime.utcnow()
    db_defect.end_date = end_date

    if db_defect.status == "new":
        db_defect.status = "working"

    history_entry = History(
        defect_id=db_defect.id,
        change=f"Инженер {user.username} назначен исполнителем задачи. Срок выполнения до {end_date.strftime('%Y-%m-%d %H:%M')}",
        date=datetime.utcnow(),
        user_id=assigned_by_user_id

    )
    db.add(history_entry)

    db.commit()
    db.refresh(db_defect)
    return {"defect": db_defect}



def get_history(db: Session, skip: int = 0, limit: int = 100):
    return db.query(History) \
        .options(
        joinedload(History.user),
        joinedload(History.defect).joinedload(Defect.project)
    ) \
        .offset(skip).limit(limit).all()

