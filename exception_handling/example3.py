l1 = ["ai", "php", "python", "ml", "java"]

try:
    index = int(input("enter index position:"))
    print(l1[index])


except IndexError :
    print("index out of range")

except ValueError:
    print("invlaid input please enter a valid number")

