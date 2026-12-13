from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .exceptions import RepositoryNotFoundError, RepositoryAlreadyExistsError

async def repository_not_found_handler(request: Request, exc: RepositoryNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )

async def repository_already_exists_handler(request: Request, exc: RepositoryAlreadyExistsError):
    return JSONResponse(
        status_code=409,
        content={"detail": str(exc)}
    )

def register_exception_handlers(app: FastAPI):
    app.add_exception_handler(RepositoryNotFoundError, repository_not_found_handler)
    app.add_exception_handler(RepositoryAlreadyExistsError, repository_already_exists_handler)