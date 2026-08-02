from src.user import User

def test_username_is_stored() -> None:
    user = User("maria")
    assert user.username == "maria"
