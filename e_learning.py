
class Lesson:
    def __init__(self, title, content, question, answer):
        self.title = title
        self.content = content
        self.question = question
        self.answer = answer

class Course:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.lessons = []

    def add_lesson(self, lesson):
        self.lessons.append(lesson)

class Student:
    def __init__(self, name):
        self.name = name
        self.enrolled_courses = []

    def enroll(self, course):
        if course not in self.enrolled_courses:
            self.enrolled_courses.append(course)
            print(f"{self.name} enrolled in {course.title}")
        else:
            print("Already enrolled.")

# --- Sample Data ---
python_course = Course("Python Basics", "Learn the fundamentals of Python.")
python_course.add_lesson(Lesson("Variables", "Variables store values.", 
                                "Which symbol is used for assignment in Python?", "="))
python_course.add_lesson(Lesson("Loops", "Loops repeat actions.", 
                                "Which keyword is used for a loop over a list?", "for"))

courses = [python_course]

# --- Simple Menu ---
def main():
    name = input("Enter your name: ")
    student = Student(name)

    while True:
        print("\n--- E-Learning Menu ---")
        print("1. View courses")
        print("2. Enroll in a course")
        print("3. View my courses")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            for i, c in enumerate(courses, 1):
                print(f"{i}. {c.title} - {c.description}")

        elif choice == "2":
            for i, c in enumerate(courses, 1):
                print(f"{i}. {c.title}")
            num = int(input("Enter course number: "))
            if 1 <= num <= len(courses):
                student.enroll(courses[num-1])

        elif choice == "3":
            if not student.enrolled_courses:
                print("You are not enrolled in any course.")
            else:
                for i, c in enumerate(student.enrolled_courses, 1):
                    print(f"{i}. {c.title}")
                num = int(input("Choose course number to open: "))
                if 1 <= num <= len(student.enrolled_courses):
                    course = student.enrolled_courses[num-1]
                    for lesson in course.lessons:
                        print(f"\nLesson: {lesson.title}")
                        print(lesson.content)
                        ans = input(f"Quiz: {lesson.question} ")
                        if ans.strip().lower() == lesson.answer.lower():
                            print("Correct!")
                        else:
                            print(f"Wrong. Correct answer: {lesson.answer}")

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
