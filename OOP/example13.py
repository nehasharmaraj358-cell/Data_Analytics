class sample:
    def display(self):
        print("this is display 1 method")

    def display(self, name):
        # sample.display(self)
        print("this is display 2 method", name)

obj = sample()
obj.display("AAA")

"""
python does not support  method overloading concept because of ambiguty
"""
