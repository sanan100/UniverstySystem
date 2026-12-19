class Course():
    courseCount = 0
    def __init__(self,courseId,name,credit):
        self.courseId = courseId
        self.name = name
        self.credit = credit
        self.__teacher = None
        self.__students = []
        Course.courseCount += 1

    @property
    def teacher(self):
        return self.__teacher

    @teacher.setter
    def teacher(self,teacher):
        if self.__teacher is not None and self.__teacher is not teacher:
            self.__teacher.removeCourse(self)
        self.__teacher = teacher
        if teacher is not None:
            teacher.addCourse(self)

    def addStudent(self,student):
        if student not in self.__students:
            self.__students.append(student)
            print("successfully added student to course")
        else:
            print("student already in this course")

    @property
    def students(self):
        return self.__students.copy()

    def __str__(self):
        teacherName = self.__teacher.name if self.__teacher else "no teacher"
        return f"COURSE ID: {self.courseId}\nNAME: {self.name}\nCREDIT: {self.credit}\nTEACHER: {teacherName}\nSTUDENTS: {len(self.__students)}"

    @classmethod
    def getCourseCount(cls):
        return cls.courseCount
