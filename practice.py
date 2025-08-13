
# Instructor 1 --> teaches many courses

# Course
#   instructor → Instructor
#   students → list of Student

# Student
#   courses → list of Course


class Instructor:
    def __init__(self, name):
        self.name = name
        self.courses = []  # list of Course objects

    def add_course(self, course):
        """Assign this instructor to a course and add it to their list."""
        self.courses.append(course)
        course.instructor = self

    def __repr__(self):
        return f"Instructor({self.name})"


class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []  # list of Course objects

    def enroll(self, course):
        """Enroll this student in a course, updating both sides of the relationship."""
        if course not in self.courses:
            self.courses.append(course)
            course.students.append(self)

    def __repr__(self):
        return f"Student({self.name})"


class Course:
    def __init__(self, title):
        self.title = title
        self.instructor = None  # an Instructor object
        self.students = []      # list of Student objects

    def __repr__(self):
        return f"Course({self.title})"


# Example usage:
inst1 = Instructor("George")
student1 = Student("Justin")
student2 = Student("Felix")

course1 = Course("Python 101")
course2 = Course("Blockchain Development")

# Assign courses to instructor
inst1.add_course(course1)
inst1.add_course(course2)

# Enroll students
student1.enroll(course1)
student1.enroll(course2)
student2.enroll(course1)

# Check relationships with human-readable output
print("Courses taught by George:", inst1.courses)
print("Students in Python 101:", course1.students)
print("Courses Mwangi is enrolled in:", student1.courses)
