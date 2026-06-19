from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from repositories.course_repository import CourseRepository
    from models.user import User
    from models.course import Course

class CourseService:
    def __init__(self, course_repository: "CourseRepository"):
        self.course_repository = course_repository

    def get_all_courses(self):
        return self.course_repository.get_all()
    
    def reserve_course(self, user: "User", course_name):
        course: "Course" = self.course_repository.get_by_name(course_name)

        if course is None:
            raise ValueError("Ce cours n'existe pas")
        
        if not user.active:
            raise ValueError("L'utilisateur n'a pas d'abonement")
        
        if len(course.reservations) >= course.max_slots:
            raise ValueError("Nombre max de resevations atteint")
        
        if user in course.reservations:
            raise ValueError("L'utilisateur ne peut pas s'inscrire plus d'une fois")
        
        reservation_list = self.course_repository.add_user_to_course(user, course)

        return reservation_list
        
