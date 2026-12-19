class Person():
    def __init__(self,name,surname,age):
        self.name = name
        self.surname = surname
        self.age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self,age):
        if age > 0:
            self.__age = age
        else:
            raise ValueError("age must be positive")

    def __str__(self):
        return f"NAME: {self.name}\nSURNAME: {self.surname}\nAGE: {self.age}"
