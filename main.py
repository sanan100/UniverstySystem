
import msvcrt
import os
from universty import University
from models.student import Student
from models.teacher import Teacher
from models.course import Course
 
uni = University("Baku State University")
 
def menu():
    options = ["Add Student", "Show All Student", "Search Student",
               "Add Teacher", "Show All Teacher", "Add Course",
               "Show All Course", "Assign Teacher", "Enroll Student",
               "Give Grade", "Top Student", "University Info", "Exit"]
    selected = 0
    while True:
        os.system("cls")
        print("====== MENU ======\n")
        for i, option in enumerate(options):
            print(">" if i == selected else " ", i + 1, option)
 
        key = msvcrt.getch()
        if key in (b'\xe0', b'\x00'):
            key = msvcrt.getch()
            if key == b'H':
                selected = (selected - 1) % len(options)
            elif key == b'P':
                selected = (selected + 1) % len(options)
        elif key == b'\r':
            return selected
 
def app():
    while True:
      try:
        choice = menu()
        os.system("cls")
        if choice == 0:
            uni.addStudent(Student(input("Name: "), input("Surname: "),
                                   int(input("Age: ")), int(input("Student ID: "))))
        elif choice == 1:
            uni.showStudents()
        elif choice == 2:
            uni.searchStudent(int(input("Student ID: ")))
        elif choice == 3:
            uni.addTeacher(Teacher(input("Name: "), input("Surname: "),
                                   int(input("Age: ")), int(input("Teacher ID: ")),
                                   input("Subject: ")))
        elif choice == 4:
            uni.showTeachers()
        elif choice == 5:
            uni.addCourse(Course(int(input("Course ID: ")), input("Course name: "),
                                 int(input("Credit: "))))
        elif choice == 6:
            uni.showCourses()
        elif choice == 7:
            uni.assignTeacher(int(input("Teacher ID: ")), int(input("Course ID: ")))
        elif choice == 8:
            uni.enroll(int(input("Student ID: ")), int(input("Course ID: ")))
        elif choice == 9:
            uni.giveGrade(int(input("Student ID: ")), int(input("Course ID: ")),
                          int(input("Grade: ")))
        elif choice == 10:
            uni.showTopStudent()
        elif choice == 11:
            print(uni)
        elif choice == 12:
            break
        input("\nDavam etmək üçün Enter basin...")
      except ValueError:
        print("please enter correct data")
        input("\nDavam etmək üçün Enter basin...")
 
 
app()