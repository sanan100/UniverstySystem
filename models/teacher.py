from models.person import Person
class Teacher(Person):
    teacherCount = 0
    def __init__(self, name, surname, age,teacherId,subject):
        super().__init__(name, surname, age)
        self.teacherId = teacherId
        self.subject = subject
        self.__courses = []
        Teacher.teacherCount += 1

    def addCourse(self,course):
        if course not in self.__courses:
            self.__courses.append(course)
            print("successfully added course to teacher")
        else:
            print("teacher already has this course")

    def removeCourse(self,course):
        if course in self.__courses:
            self.__courses.remove(course)

    @property
    def courses(self):
        return self.__courses.copy()

    def __str__(self):
        return f"ID: {self.teacherId}\n{super().__str__()}\nSUBJECT: {self.subject}\nCOURSES: {len(self.__courses)}"

    @classmethod
    def getTeacherCount(cls):
        return cls.teacherCount
