from models.student import Student
from models.teacher import Teacher
from models.course import Course
from models.envolment import Enrollment
class University():
    def __init__(self,name):
        self.name = name
        self.__students = {}
        self.__teachers = {}
        self.__courses = {}
        self.__enrollments = []

    def addStudent(self,student):
        if student.studentId in self.__students:
            print("student id already exists")
        else:
            self.__students[student.studentId] = student
            print("successfully added student")

    def addTeacher(self,teacher):
        if teacher.teacherId in self.__teachers:
            print("teacher id already exists")
        else:
            self.__teachers[teacher.teacherId] = teacher
            print("successfully added teacher")

    def addCourse(self,course):
        if course.courseId in self.__courses:
            print("course id already exists")
        else:
            self.__courses[course.courseId] = course
            print("successfully added course")

    def findStudent(self,studentId):
        return self.__students.get(studentId)

    def findTeacher(self,teacherId):
        return self.__teachers.get(teacherId)

    def findCourse(self,courseId):
        return self.__courses.get(courseId)

    def assignTeacher(self,teacherId,courseId):
        teacher = self.findTeacher(teacherId)
        course = self.findCourse(courseId)
        if teacher is None or course is None:
            print("teacher or course not found")
            return
        course.teacher = teacher

    def enroll(self,studentId,courseId):
        student = self.findStudent(studentId)
        course = self.findCourse(courseId)
        if student is None or course is None:
            print("student or course not found")
            return None
        for enrollment in self.__enrollments:
            if enrollment.student == student and enrollment.course == course:
                print("student already enrolled")
                return enrollment
        enrollment = Enrollment(student,course)
        self.__enrollments.append(enrollment)
        course.addStudent(student)
        return enrollment

    def giveGrade(self,studentId,courseId,grade):
        for enrollment in self.__enrollments:
            if enrollment.student.studentId == studentId and enrollment.course.courseId == courseId:
                enrollment.setGrade(grade)
                return
        print("enrollment not found")

    def getTopStudent(self):
        if len(self.__students) == 0:
            return None
        return max(self.__students.values(), key=lambda s: s.getAverage())

    @property
    def students(self):
        return list(self.__students.values())

    @property
    def teachers(self):
        return list(self.__teachers.values())

    @property
    def courses(self):
        return list(self.__courses.values())

    @property
    def enrollments(self):
        return self.__enrollments.copy()

    def __str__(self):
        return f"UNIVERSITY: {self.name}\nSTUDENTS: {len(self.__students)}\nTEACHERS: {len(self.__teachers)}\nCOURSES: {len(self.__courses)}\nENROLLMENTS: {len(self.__enrollments)}"
