from fastapi import APIRouter
from app.api import user, project, defect, auth

router = APIRouter()

# Подключаем роуты по отдельным ресурсам
router.include_router(user.router, prefix="/users", tags=["Users"])
router.include_router(project.router, prefix="/projects", tags=["Projects"])
router.include_router(defect.router, prefix="/defects", tags=["Defects"])
router.include_router(auth.router, prefix="/auth", tags=["Auth"])