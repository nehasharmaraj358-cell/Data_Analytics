""" li = [element  loop  condition]

"""

l1 = [56,22,45,79,23,10,24]

l2 =[]

for element in l1:
    if element%2 == 0:
        l2.append(element)

    print(l1)
    print(l2)

#with using filter function

l2 = list(filter(lambda element : element%2 == 0, l1))

print(l2)

#with using list comprehension

l2 = [element for element in l1 if element%2 == 0]
print(l2)