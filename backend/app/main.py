
from fastapi import FastAPI
from app.routes.dataset_routes import router as dataset_router
from app.routes.cleaning_routes import router as cleaning_router

app = FastAPI(
    title="AI-DataLab",
    description="Data Science and Machine Learning Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI-DataLab!",
        "status": "Backend is running"
    }

app.include_router(dataset_router)
app.include_router(cleaning_router)