"""
__in prefix which is make to private specific data member
"""

class product :
    def __init__(self):
        self.mobile = 15000
        self.__laptop = 60000

    def display(self):
        print("mobile :", self.mobile)
        print("laptop :", self.__laptop)

    def changeprice(self, laptop_amount, mobile_amount):
        self.__laptop = laptop_amount
        self.mobile = mobile_amount


obj = product()
print(obj.mobile)

#print(obj.__laptop)
obj.changeprice(11500,25000)
obj.display()