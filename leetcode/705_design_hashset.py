class MyHashSet(object):

    def __init__(self):
       self.__data = [] 

    def add(self, key):
       if key not in self.__data: 
        self.__data.append(key)
        

    def remove(self, key):
       if key in self.__data:
        self.__data.remove(key)
        

    def contains(self, key):
       return key in self.__data

