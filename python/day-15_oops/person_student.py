class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        return self.name, self.age
class Student(Person):
    def __init__(self, name, age, roll_no, course):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.course = course
    def display(self):
        return (*super().display(), self.roll_no, self.course)
p = Person("bena", 20)
s = Student("bena", 20, 3, "aids")
print(p.display())
print(s.display())

        
