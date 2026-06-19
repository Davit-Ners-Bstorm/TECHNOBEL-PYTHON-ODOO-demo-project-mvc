from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from services.course_service import CourseService

class CourseController:
    def __init__(self, course_service: "CourseService"):
        self.course_service = course_service

    def list_courses(self):
        courses = self.course_service.get_all_courses()

        print("STATUS(200) - Liste des cours")
        for course in courses:
            reserved_slots = len(course.reservations)
            print(f"- {course.name} ({reserved_slots}/{course.max_slots} reservations)")
    
    def reserve_course(self, user, course_name):
        try:
            course = self.course_service.reserve_course(user, course_name)
            print(f'STATUS(201) - Reservation validée')
        except ValueError as error:
            print(f'error : {error}')
