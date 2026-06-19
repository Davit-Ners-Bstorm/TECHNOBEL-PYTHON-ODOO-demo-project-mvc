from models.course import Course

class CourseRepository:
    def create(self, name, max_slots):
        course = Course(name, max_slots)
        return course
    
    def get_all(self):
        return Course.allCourses

    def get_by_id(self, course_id):
        for course in Course.allCourses:
            if course.id == course_id:
                return course
        return None
    
    def get_by_name(self, name):
        for c in Course.allCourses:
            if c.name == name:
                return c
        return None
    
    def add_user_to_course(self, user, course):
        course.reservations.append(user)
        return course.reservations
