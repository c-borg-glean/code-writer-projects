from src.utils import generate_id


class UserManager:
    """A simple user management class."""

    def __init__(self):
        self.users = {}

    def create_user(self, name, email):
        user_id = generate_id()
        user = {
            "id": user_id,
            "name": name,
            "email": email,
        }
        self.users[user_id] = user
        return user

    def get_user(self, user_id):
        return self.users.get(user_id)

    def delete_user(self, user_id):
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False

    def list_users(self):
        return list(self.users.values())
