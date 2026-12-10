from app.schemas.repository import RepositoryCreate

repositories = []

def get_repositories():
    return repositories

def create_repository(repository: RepositoryCreate):
    repository_data = repository.model_dump(mode="json")
    repositories.append(repository_data)
    return repository_data