
from fastapi import APIRouter
from app.schemas.repository import RepositoryCreate, RepositoryResponse
from app.services import repository_service

router = APIRouter(
    prefix="/repositories",
    tags=["repositories"]
)

@router.get("/", response_model=list[RepositoryResponse])
def get_repositories():
    return repository_service.get_repositories()

@router.post("/", response_model=RepositoryResponse, status_code=201)
def create_repository(repository: RepositoryCreate):
    return repository_service.create_repository(repository)
