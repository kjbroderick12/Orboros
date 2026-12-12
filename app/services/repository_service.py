from sqlalchemy.orm import Session

from app.models.repository import Repository
from app.schemas.repository import RepositoryCreate


def create_repository(db: Session, repository: RepositoryCreate):
    try:
        db_repository = Repository(
            name=repository.name,
            github_url=str(repository.github_url)
        )

        db.add(db_repository)
        db.commit()
        db.refresh(db_repository)

        return db_repository

    except Exception:
        db.rollback()
        raise

def get_repositories(db: Session):
    return db.query(Repository).all()

    