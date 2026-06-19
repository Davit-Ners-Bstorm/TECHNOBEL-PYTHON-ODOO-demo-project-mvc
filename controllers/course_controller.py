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
            print(f"{course.id}. {course.name} ({reserved_slots}/{course.max_slots} reservations)")

    def reserve_course(self, request_body):
        try:
            user_id = int(request_body["user_id"])
            course_id = int(request_body["course_id"])

            self.course_service.reserve_course(user_id, course_id)
            print("STATUS(201) - Reservation validee")
        except KeyError as error:
            print(f"STATUS(400) - Champ manquant: {error}")
        except ValueError as error:
            print(f"STATUS(400) - {error}")
