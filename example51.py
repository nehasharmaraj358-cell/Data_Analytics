#find out even and odd number

l1= [45,52,2,4,6,58,63]
l2= [element for element in l1 if element%2==0]   #  print only number
print(l2)


l2= [(element, "Even") for element in l1 if element%2==0] # even number

print(l2)

l2= [(element,"Even") if element%2==0 else (element,"odd") for element in l1] # even and odd 
print(l2)