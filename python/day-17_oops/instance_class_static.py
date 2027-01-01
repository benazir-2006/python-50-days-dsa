class Demo:
    rate = 2
    def __init__(self, n):
        self.n = n
    def inst(self):
        return self.n * self.rate   
    @classmethod
    def clsm(cls, r):
        cls.rate = r                  
    @staticmethod
    def stat(n):
        return n > 0                       
