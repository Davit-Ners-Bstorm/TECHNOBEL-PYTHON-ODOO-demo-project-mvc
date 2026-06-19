class User:
    nextId = 1
    allUsers = []

    def __init__(self, username, email, active = False):
        self.username = username
        self.email = email
        self.active = active
        self._id = User.nextId
        User.nextId += 1
        User.allUsers.append(self)

    @property
    def id(self):
        return self._id
        
    @property
    def username(self):
        return self._username
    @username.setter
    def username(self, value):
        self._username = value
    
    @property
    def email(self):
        return self._email
    @email.setter
    def email(self, value):
        self._email = value

    @property
    def active(self):
        return self._active
    @active.setter
    def active(self, value):
        self._active = value

    def __str__(self):
        return f'USER({self.username}-{self.email})'
    
    def __repr__(self):
        return f'USER({self.username}-{self.email})'
