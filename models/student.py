from person import *
class Student(Person):
    studentCount = 0
    def __init__(self, name, surname, age,studentId):
        super().__init__(name, surname, age)
        self.sudentId = studentId
        self.__grades = []
        Student.studentCount += 1

    def addGrade(self,grade):
        self.grade = grade
        if 0 < grade < 100:
           self.__grades.append(grade)
        else:
             print("greade must be positive ")
        print("succefly added student.")

    @property
    def grades(self):
        return self.__grades.copy()

    def getAvarage(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def __str__(self):
        return f"ID: {self.sudentId}{()._super_str__()}"

    @classmethod
    def getStudentCount(cls):
        return cls.studentCount