class Duration:
    def __init__(self, minutes):
        self.minutes = minutes
    def __add__(self, other):
        return Duration(self.minutes + other.minutes)
    def __str__(self):
        return f"{self.minutes} mins"
d1 = Duration(30)
d2 = Duration(60)
total = d1 + d2
print(total)   
