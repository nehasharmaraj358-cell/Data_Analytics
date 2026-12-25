try:
    num1 = int(input("enter a num1:"))
    num2 = int(input("enter a num2:"))

    ans = num1/ num2
    print(ans)

except ZeroDivisionError :
    print("cannot divide by zero")
except ValueError:
    print("invalid input")