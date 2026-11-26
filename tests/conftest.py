import pytest
from fastapi.testclient import TestClient
from app.config import Settings
from app.repository import TaskRepository
from app.service import TaskService
from app.main import app

@pytest.fixture
def client(tmp_path, monkeypatch):
    import app.main as main
    db = str(tmp_path / "test.db")
    repo = TaskRepository(db)
    monkeypatch.setattr(main, "settings", Settings(db, "test-secret", "test"))
    monkeypatch.setattr(main, "repository", repo)
    monkeypatch.setattr(main, "service", TaskService(repo))
    return TestClient(app)
