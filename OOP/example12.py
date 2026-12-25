"""
getter and setter method
"""

class student :
    def __init__(self, id , name):
        self.id = id
        self.name = name

    #getter and setter method
    def setId(self,id):
        self.id = id

    def getId(self):
        return self.id

    def setName(self, name):
        self.name= name

    def getName(self):
        return self.name 

obj = student(1, "aaa")

print(obj.id)
print(obj.name)

obj.setId(11)
obj.setName("nehaa")

print(obj.id)
print(obj.name)
    