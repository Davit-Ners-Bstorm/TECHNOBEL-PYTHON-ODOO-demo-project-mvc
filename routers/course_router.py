class CourseRouter:
    def __init__(self, course_controller):
        self.course_controller = course_controller

    def get_courses(self):
        print("GET COURSES")
        self.course_controller.list_courses()
    
    def post_reservation(self, request_body):
        print('POST RESERVATION')
        self.course_controller.reserve_course(request_body)
