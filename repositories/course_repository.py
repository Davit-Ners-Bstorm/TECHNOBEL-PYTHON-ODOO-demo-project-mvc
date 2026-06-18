from models.course import Course

class CourseRepository:
    def create(self, name, max_slots):
        course = Course(name, max_slots)
        return course
    
    def get_all(self):
        return Course.allCourses
    
    def get_by_name(self, name):
        for c in Course.allCourses:
            if c.name == name:
                return c
        return None