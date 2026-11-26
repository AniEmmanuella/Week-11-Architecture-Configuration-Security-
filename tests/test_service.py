import pytest
from app.repository import TaskRepository
from app.service import TaskService

def test_service_validates_and_creates(tmp_path):
    service = TaskService(TaskRepository(str(tmp_path / "tasks.db")))
    item = service.create_task("  Prepare report  ")
    assert item["title"] == "Prepare report"

@pytest.mark.parametrize("title", ["", "   ", "x" * 121, None])
def test_service_rejects_invalid_title(tmp_path, title):
    service = TaskService(TaskRepository(str(tmp_path / "tasks.db")))
    with pytest.raises(ValueError):
        service.create_task(title)

def test_repository_returns_none_for_missing_id(tmp_path):
    repo = TaskRepository(str(tmp_path / "tasks.db"))
    assert repo.get(999) is None
