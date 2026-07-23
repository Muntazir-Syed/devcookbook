from fastapi import FastAPI
from app.routes.recipes import router as recipes_router

app = FastAPI(
    title="DevCookbook",
    description="Community-driven developer knowledge base",
    version="0.1.0"
)

app.include_router(recipes_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to DevCookbook 🚀",
        "status": "running"
    }