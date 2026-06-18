from models.user import User

class UserRepository:
    def create_user(self, username, email):
        user = User(username, email)
        return user
    
    def get_all(self):
        return User.allUsers
    