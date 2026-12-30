
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.repository import RepositoryCreate, RepositoryResponse, RepositoryUpdate
from app.services import repository_service
from app.database.dependencies import get_db

router = APIRouter(
    prefix="/repositories",
    tags=["repositories"]
)

@router.get("/", response_model=list[RepositoryResponse])
def get_repositories(db: Session = Depends(get_db)):
    return repository_service.get_repositories(db)

@router.get("/{repository_id}", response_model=RepositoryResponse)
def get_repository(repository_id: int, db: Session = Depends(get_db)):
    return repository_service.get_repository(db, repository_id)

@router.post("/", response_model=RepositoryResponse, status_code=201)
def create_repository(repository: RepositoryCreate, db: Session = Depends(get_db)):
    return repository_service.create_repository(db, repository)

@router.put("/{repository_id}", response_model=RepositoryResponse, status_code=200)
def update_repository(repository_id: int, repository: RepositoryUpdate, db: Session = Depends(get_db)):
    return repository_service.update_repository(db, repository_id, repository)

@router.delete("/{repository_id}", response_model=RepositoryResponse, status_code=200)
def delete_repository(repository_id: int, db: Session = Depends(get_db)):
    return repository_service.delete_repository(db, repository_id)
