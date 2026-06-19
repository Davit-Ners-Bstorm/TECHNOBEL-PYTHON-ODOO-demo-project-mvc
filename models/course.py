class Course:
    allCourses = []
    nextId = 1

    def __init__(self, name, max_slots):
        self._id = Course.nextId
        self.name = name
        self.max_slots = max_slots
        self.reservations = []
        Course.nextId += 1
        Course.allCourses.append(self)

    @property
    def id(self):
        return self._id

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        self._name = value
    
    @property
    def max_slots(self):
        return self._max_slots
    @max_slots.setter
    def max_slots(self, value):
        self._max_slots = value

    def __str__(self):
        return f'COURSE ({self.name}-{self.max_slots})'
    
    def __repr__(self):
        return f'COURSE ({self.name}-{self.max_slots})'
