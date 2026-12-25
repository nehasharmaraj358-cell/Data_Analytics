"""
try: to contain error block

except: to contain error handling code

else:
    only excute when there is no exception  in code
    
finally : always excute
"""

try:
    num1 = int(input("enter a num1:"))
    num2 =  int(input("enter a num2:"))
    ans = num1/ num2

except ZeroDivisionError:
    print("cannot divide by zero")
except ValueError:
    print("invalid input")
else:
    print(ans)
finally:
    print("THANK YOU FOR USING THIS APP")