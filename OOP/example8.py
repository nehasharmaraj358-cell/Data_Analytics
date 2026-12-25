 # multiple inheritance

class parentA :
    def __init__(self):
        self.num1 = 10

class parentB :
    def __init__(self):
        self.num2 = 20

class child (parentA, parentB):
    def __init__(self):
        parentA.__init__(self)
        parentB.__init__(self)

    def addition(self):
        self.ans = self.num1 + self.num2
        print(self.ans)

obj = child()
obj.addition()