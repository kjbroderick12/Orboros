from fastapi import FastAPI
from .routers import repositories

from .core.exception_handlers import register_exception_handlers

app = FastAPI(
    title="Orboros API",
    description="AI-powered developer productivity and code intelligence platform.",
    version="0.1.0"
)

register_exception_handlers(app)

app.include_router(repositories.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Orboros!"}