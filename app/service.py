class TaskService:
    """Business rules: validate inputs and coordinate repository operations."""
    def __init__(self, repository):
        self.repository = repository

    def create_task(self, title):
        if not isinstance(title, str):
            raise ValueError("title must be text")
        title = title.strip()
        if not title:
            raise ValueError("title is required")
        if len(title) > 120:
            raise ValueError("title must be 120 characters or fewer")
        return self.repository.create(title)

    def get_task(self, task_id):
        if not isinstance(task_id, int) or task_id < 1:
            raise ValueError("task_id must be a positive integer")
        return self.repository.get(task_id)

    def complete_task(self, task_id):
        if not isinstance(task_id, int) or task_id < 1:
            raise ValueError("task_id must be a positive integer")
        return self.repository.mark_complete(task_id)
