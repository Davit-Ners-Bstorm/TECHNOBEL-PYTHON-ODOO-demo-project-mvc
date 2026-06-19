from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from services.user_service import UserService


class UserController:
    def __init__(self, user_service: "UserService"):
        self.user_service = user_service

    def list_users(self):
        users = self.user_service.get_all_users()

        print("STATUS(200) - Liste des utilisateurs")
        for index, user in enumerate(users, start=1):
            status = "actif" if user.active else "inactif"
            print(f"{index}. {user.username} - {user.email} ({status})")
