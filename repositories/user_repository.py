from models.user import User

class UserRepository:
    def create_user(self, username, email, active=False):
        user = User(username, email, active)
        return user
    
    def get_all(self):
        return User.allUsers

    def get_by_id(self, user_id):
        for user in User.allUsers:
            if user.id == user_id:
                return user
        return None
    
