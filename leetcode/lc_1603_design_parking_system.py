class ParkingSystem(object):

    def __init__(self, big, medium, small):
        self.big = big
        self.medium = medium
        self.small = small
        

    def addCar(self, carType):
       if carType == 1:
        slot = self.big
       elif carType == 2:
        slot = self.medium
       else:
        slot = self.small
       if slot > 0:
        if carType == 1:
            self.big = self.big - 1
        elif carType == 2:
            self.medium = self.medium - 1
        else:
            self.small = self.small - 1
        return True
       else:
        return False
c1 = ParkingSystem(1, 1, 0)
param = c1.addCar(1)
print(param)


