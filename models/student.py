from models.person import Person
class Student(Person):
    studentCount = 0
    def __init__(self, name, surname, age,studentId):
        super().__init__(name, surname, age)
        self.studentId = studentId
        self.__grades = []
        Student.studentCount += 1

    def addGrade(self,grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
            return True
        print("grade must be between 0 and 100")
        return False

    def updateGrade(self,oldGrade,newGrade):
        if not 0 <= newGrade <= 100:
            print("grade must be between 0 and 100")
            return False
        if oldGrade in self.__grades:
            self.__grades[self.__grades.index(oldGrade)] = newGrade
        else:
            self.__grades.append(newGrade)
        return True

    @property
    def grades(self):
        return self.__grades.copy()

    def getAverage(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def __str__(self):
        return f"ID: {self.studentId}\n{super().__str__()}\nAVERAGE: {self.getAverage():.2f}"

    @classmethod
    def getStudentCount(cls):
        return cls.studentCount
