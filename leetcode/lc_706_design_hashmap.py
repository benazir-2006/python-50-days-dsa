class MyHashMap(object):

    def __init__(self):
        self.data = []
        

    def put(self, key, value):
        for pair in self.data:
            if pair[0] == key:
               pair[1] = value
               return
        self.data.append([key, value])

        

    def get(self, key):
        for pair in self.data:
            if pair[0] == key:
                return pair[1]
        return -1
        

    def remove(self, key):
        for i, pair in enumerate(self.data):
            if pair[0] == key:
                self.data.pop(i)
                return

