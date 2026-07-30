from models.user import User

class UserRepository:
    
    _users: list[User] = [
        User("Lewis", "De leon", 27, "lewis.deleon@gmail.com"),
        User("Jilenis", "Aquino", 25, "jilenis.aquino@gmail.com"),
        User("Milenis", "Aquino", 54, "milenis.aquino@hotmail.com"),
    ]

    def __init__(self) -> None:
        pass

    def find_all(self) -> list[User]:
        """Retorna todos los usuarios registrados."""
        return self._users

    def create_one(self, user: User):
        self._users.append(user)
