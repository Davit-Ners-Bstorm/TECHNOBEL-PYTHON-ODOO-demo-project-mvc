from models.user import User

class UserRepository:
    def create_user(self, username, email, active=False):
        user = User(username, email, active)
        return user
    
    def get_all(self):
        return User.allUsers
    
