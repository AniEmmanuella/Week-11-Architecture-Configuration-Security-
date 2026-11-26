import sqlite3
from pathlib import Path

class TaskRepository:
    """Persistence layer: SQL details stay out of the service/API layers."""
    def __init__(self, database_path: str):
        self.database_path = database_path
        Path(database_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    completed INTEGER NOT NULL DEFAULT 0
                )
            """)

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def create(self, title: str) -> dict:
        with self._connect() as conn:
            cur = conn.execute("INSERT INTO tasks(title) VALUES (?)", (title,))
            task_id = cur.lastrowid
        return self.get(task_id)

    def get(self, task_id: int):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT id, title, completed FROM tasks WHERE id = ?", (task_id,)
            ).fetchone()
        if row is None:
            return None
        return {"id": row[0], "title": row[1], "completed": bool(row[2])}

    def list_all(self):
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, title, completed FROM tasks ORDER BY id"
            ).fetchall()
        return [{"id": r[0], "title": r[1], "completed": bool(r[2])} for r in rows]

    def mark_complete(self, task_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute(
                "UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,)
            )
        return cur.rowcount == 1
