from fastapi import FastAPI
from app.api import router as api_router
from starlette.middleware.cors import CORSMiddleware

app = FastAPI(title="System Control API")

# Разрешаем фронтенду делать запросы
origins = [
    "http://localhost:3000",  # твой фронтенд
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # разрешённые источники
    allow_credentials=True,
    allow_methods=["*"],         # все методы (GET, POST...)
    allow_headers=["*"],         # все заголовки
)

app.include_router(api_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "System Control API is running 🚀"}