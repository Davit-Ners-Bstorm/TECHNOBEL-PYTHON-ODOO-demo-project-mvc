from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from repositories.course_repository import CourseRepository
    from repositories.user_repository import UserRepository
    from models.user import User
    from models.course import Course

class CourseService:
    def __init__(self, course_repository: "CourseRepository", user_repository: "UserRepository"):
        self.course_repository = course_repository
        self.user_repository = user_repository

    def get_all_courses(self):
        return self.course_repository.get_all()
    
    def reserve_course(self, user_id, course_id):
        user: "User" = self.user_repository.get_by_id(user_id)
        course: "Course" = self.course_repository.get_by_id(course_id)

        if user is None:
            raise ValueError("Cet utilisateur n'existe pas")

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
        
