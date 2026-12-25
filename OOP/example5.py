"""
single level inheritance

   parent 
     |
     v
     
"""

class parent :
    def display_parent(self):
        print("parents class method invoke")

class child(parent):
    def display_child(self):
        print("child class display is here")

# note : always create object of child (derived) class

obj = child()
obj.display_parent()
obj.display_child()