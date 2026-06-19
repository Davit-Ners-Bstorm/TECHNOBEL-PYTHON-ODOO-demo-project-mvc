class UserRouter:
    def __init__(self, user_controller):
        self.user_controller = user_controller

    def get_users(self):
        print("GET USERS")
        self.user_controller.list_users()
