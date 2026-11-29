"""
types of function

there are mainly two types of function

1) built-in function : predefined by python
   e.g. print(), len(), input(),...etc.
   
2) user defined function : which is created by user as per requirments



funtion categories :

there are 4 categories of functions

1) function without parameter and function without return type
  syntax:
      def funname():
        block of statements

2) function with parameter and function without return type

   syntax:
        def funname(parameter):
           pass

3) function with parameter and function with return type:
     
   def funname(parameter):
     return value

4) function without parameter and function with return type:


"""

def greeting(name): #agrument
    print(f"hello {name}, good morning !")  #categ1

greeting("neha") #parameter
greeting("priyanka") 



def operations(value1,value2): #cate3
    return value1 + value2
print(operations(10,20))