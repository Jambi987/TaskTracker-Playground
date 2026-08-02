from src.task import Task

def test_task_is_initially_incomplete() -> None:
    task = Task("Learn Git")
    assert task.completed is False

def test_mark_complete() -> None:
    task = Task("Learn Git")
    task.mark_complete()
    assert task.completed is True
