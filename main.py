from controllers.course_controller import CourseController
from controllers.user_controller import UserController
from repositories.course_repository import CourseRepository
from repositories.user_repository import UserRepository
from routers.course_router import CourseRouter
from routers.user_router import UserRouter
from services.course_service import CourseService
from services.user_service import UserService


def build_app():
    course_repository = CourseRepository()
    user_repository = UserRepository()

    course_service = CourseService(course_repository)
    user_service = UserService(user_repository)

    course_controller = CourseController(course_service)
    user_controller = UserController(user_service)

    course_router = CourseRouter(course_controller)
    user_router = UserRouter(user_controller)

    return course_repository, user_repository, course_router, user_router


def seed_data(course_repository, user_repository):
    course_repository.create("Python", 2)
    course_repository.create("Odoo", 1)
    course_repository.create("JavaScript", 3)

    return {
        "1": user_repository.create_user("Alice", "alice@example.com", active=True),
        "2": user_repository.create_user("Bob", "bob@example.com", active=True),
        "3": user_repository.create_user("Charlie", "charlie@example.com", active=False),
    }


def show_menu():
    print("\n=== Simulation API ===")
    print("1. GET /courses")
    print("2. POST /reservations")
    print("3. GET /users")
    print("0. Quitter")


def ask_user(users, user_router):
    user_router.get_users()
    user_id = input("Choisir un utilisateur: ")
    return users.get(user_id)


def ask_course_name():
    return input("Nom du cours: ")


def run_console(course_router, user_router, users):
    while True:
        show_menu()
        choice = input("Choix: ")

        if choice == "1":
            course_router.get_courses()
        elif choice == "2":
            user = ask_user(users, user_router)
            if user is None:
                print("STATUS(400) - Utilisateur invalide")
                continue

            course_name = ask_course_name()
            course_router.post_reservation(user, course_name)
        elif choice == "3":
            user_router.get_users()
        elif choice == "0":
            print("Fin de la simulation")
            break
        else:
            print("STATUS(404) - Route inconnue")


def main():
    course_repository, user_repository, course_router, user_router = build_app()
    users = seed_data(course_repository, user_repository)
    run_console(course_router, user_router, users)


if __name__ == "__main__":
    main()
