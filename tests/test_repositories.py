from app.models.repository import Repository

def test_get_repositories(client, db):

    repository = Repository(
        name="Orboros",
        github_url="https://github.com/example/orboros"
    )

    db.add(repository)
    db.commit()
    db.refresh(repository)
    
    response = client.get("/repositories/")

    assert response.json()[0]["name"] == repository.name
    assert response.json()[0]["github_url"] == str(repository.github_url)
    assert response.status_code == 200