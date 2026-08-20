class Counter():
    def __init__(self):
        self.value = 0

    def incr(self):
        self.value += 1

    def decr(self):
        self.value -= 1

    def incrby(self,n):
        self.value += n

    def decrby(self,n):
        self.value -= n




obj1 = Counter()


