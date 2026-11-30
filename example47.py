"""
find out even numbers from given list :

"""

number_list = [45,55,56,22,44,52,5,52]

#without using filter function

even_list =[]

def findEven():
    for num in number_list:
        if num%2 == 0:
            even_list.append(num)

findEven()
print(even_list)

#with using filter function and regular function

def findEven(number):
    if number %2 == 0:
        return number
result = list(filter(findEven, number_list))
print(result)

#with using filter and lambda function

result = list(filter(lambda number : number %2 == 0, number_list))
print(result)