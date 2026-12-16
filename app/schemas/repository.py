from pydantic import BaseModel, HttpUrl, ConfigDict

class RepositoryCreate(BaseModel):
    name: str
    github_url: HttpUrl

class RepositoryResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    
    name: str
    github_url: HttpUrl

class RepositoryUpdate(BaseModel):
    name: str
    github_url: HttpUrl