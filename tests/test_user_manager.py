from src.user_manager import UserManager


def test_create_user():
    manager = UserManager()
    user = manager.create_user("Alice", "alice@example.com")
    assert user["name"] == "Alice"
    assert user["email"] == "alice@example.com"
    assert "id" in user


def test_get_user():
    manager = UserManager()
    user = manager.create_user("Bob", "bob@example.com")
    fetched = manager.get_user(user["id"])
    assert fetched == user


def test_get_nonexistent_user():
    manager = UserManager()
    assert manager.get_user("nonexistent-id") is None


def test_delete_user():
    manager = UserManager()
    user = manager.create_user("Charlie", "charlie@example.com")
    assert manager.delete_user(user["id"]) is True
    assert manager.get_user(user["id"]) is None


def test_delete_nonexistent_user():
    manager = UserManager()
    assert manager.delete_user("nonexistent-id") is False


def test_list_users():
    manager = UserManager()
    manager.create_user("Alice", "alice@example.com")
    manager.create_user("Bob", "bob@example.com")
    users = manager.list_users()
    assert len(users) == 2
