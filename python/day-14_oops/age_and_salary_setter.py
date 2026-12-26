class Age:
    def __init__(self, age):
        self.age = age
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self, value):
        if 0 <= value <= 120:
            self.__age = value
        else:
            print("Invalid age")
class Employee:
    def __init__(self, salary):
        self.salary = salary
    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self, value):
        if value >= 0:
            self.__salary = value
        else:
            print("Invalid salary")
a = Age(21)
print(a.age)
a.age = 150
e = Employee
print(e.salary)
e.salary = -100
    
