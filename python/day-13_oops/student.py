class student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark
    def display_info(self):
        print(f"Name : {self.name}, Marks : {self.mark}")
    def is_pass(self):
        return self.mark >=40
s1 = student("bena", 92)
s2 = student("john", 34)
s1.display_info()
print(s1.is_pass())
s2.is_pass()
print(s2.display_info())
    
