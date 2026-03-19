from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "LLM Document Search API"}


def test_query_endpoint_success(monkeypatch):
    monkeypatch.setattr(
        "app.routes.generate_answer",
        lambda q: f"Mocked answer for: {q}"
    )

    response = client.post("/query/", params={"q": "What is FAISS?"})

    assert response.status_code == 200
    assert response.json()["answer"] == "Mocked answer for: What is FAISS?"


def test_query_endpoint_empty():
    response = client.post("/query/", params={"q": ""})
    assert response.status_code == 400
    assert response.json()["detail"] == "Query cannot be empty"


def test_query_endpoint_missing_param():
    response = client.post("/query/")
    assert response.status_code == 422