class Enrollment():
    enrollmentCount = 0
    def __init__(self,student,course):
        self.student = student
        self.course = course
        self.__grade = None
        Enrollment.enrollmentCount += 1

    @property
    def grade(self):
        return self.__grade

    def setGrade(self,grade):
        if not 0 <= grade <= 100:
            print("grade must be between 0 and 100")
            return
        if self.__grade is None:
            self.student.addGrade(grade)
        else:
            self.student.updateGrade(self.__grade,grade)
        self.__grade = grade
        print("successfully added grade")

    def __str__(self):
        grade = self.__grade if self.__grade is not None else "no grade"
        return f"STUDENT: {self.student.name} {self.student.surname}\nCOURSE: {self.course.name}\nGRADE: {grade}"

    @classmethod
    def getEnrollmentCount(cls):
        return cls.enrollmentCount
