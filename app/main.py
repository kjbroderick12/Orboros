
from fastapi import FastAPI
from app.routers import repositories

app = FastAPI(
    title="Orboros API",
    description="AI-powered developer productivity and code intelligence platform.",
    version="0.1.0"
)

app.include_router(repositories.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Orboros!"}