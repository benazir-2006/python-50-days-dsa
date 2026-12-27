class Employee:
    def __init__(self, emp_id, name, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.base_salary = base_salary
    def calculate_pay(self):
        return self.base_salary
    def summary(self):
        return (self.emp_id, self.name, "Employee", self.calculate_pay())
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, base_salary, hra):
        super().__init__(emp_id, name, base_salary)
        self.hra = hra
    def calculate_pay(self):
        return super().calculate_pay() + self.hra
    def summary(self):
        return (self.emp_id, self.name, "FullTimeEmployee", self.calculate_pay())
class Manager(FullTimeEmployee):
    def __init__(self, emp_id, name, base_salary, hra, bonus):
        super().__init__(emp_id, name, base_salary, hra)
        self.bonus = bonus
    def calculate_pay(self):
        return super().calculate_pay() + self.bonus
    def summary(self):
        return (self.emp_id, self.name, "Manager", self.calculate_pay())
e = Employee(101, "Asha", 25000)
f = FullTimeEmployee(102, "Karthik", 30000, 5000)
m = Manager(103, "Bena", 50000, 8000, 10000)
staff = [e, f, m]
for person in staff:
    print(person.summary())
