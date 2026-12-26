class PinCheck:
    def __init__(self, pin):
        self.__pin = pin
    def verify_pin(self, pin):
        if pin == self.__pin:
            return True
        else:
            return False
    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin:
            self.__pin = new_pin
            return "pin updated"
        return "wrong old pin"
pin = PinCheck(1234)
print(pin.verify_pin(1234))
print(pin.change_pin(1234,1245))
print(pin.verify_pin(1245))
        
