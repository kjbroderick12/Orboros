from sqlalchemy.orm import Session

from app.models.repository import Repository
from app.schemas.repository import RepositoryCreate

from app.core.exceptions import (RepositoryNotFoundError, RepositoryAlreadyExistsError)


def create_repository(db: Session, repository: RepositoryCreate):
    try:
        existing_repository = db.query(Repository).filter(Repository.github_url == str(repository.github_url)).first()

        db_repository = Repository(
            name=repository.name,
            github_url=str(repository.github_url)
        )

        if existing_repository:
            raise RepositoryAlreadyExistsError("This repository has already been added.")

        db.add(db_repository)
        db.commit()
        db.refresh(db_repository)

        return db_repository

    except Exception:
        db.rollback()
        raise

def get_repositories(db: Session):
    return db.query(Repository).all()

def get_repository(db: Session, repository_id: int):
    repository = db.get(Repository, repository_id)

    if repository is None:
        raise RepositoryNotFoundError(f"Repository {repository_id} was not found.")

    return repository

    