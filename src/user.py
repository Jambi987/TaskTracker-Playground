"""User model used by TaskTracker."""

class User:
    def __init__(self, username: str) -> None:
        self.username = username


def is_valid_username(username: str) -> bool:
    return bool(username.strip())
