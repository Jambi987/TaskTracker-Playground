"""Task model used by TaskTracker."""

class Task:
    def __init__(self, title: str) -> None:
        self.title = title
        self.completed = False

    def mark_complete(self) -> None:
        self.completed = True
