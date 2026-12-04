#without using list comprehension

l1 = [10,20,12,55,25,26]
new_l1 = []

for element in l1:
    new_l1.append(element+5)

    print(l1)
    print(new_l1)


#with using map

l1 = [10,20,12,55,25,26]

l1= list(map(lambda element : element +5, l1))
print(l1)

#with using list comprehension

l1 = [10,20,12,55,25,26]

l1= [ element+5 for element in l1]

print(l1)