class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def total_pay(self):
        return self.salary
class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def total_pay(self):
        return super().total_pay() + self.bonus
e = Employee("bena", 50000)
m = Manager("bena", 50000, 500)
print(e.total_pay())
print(m.total_pay())
    

        
