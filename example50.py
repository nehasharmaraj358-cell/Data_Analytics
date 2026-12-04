#fetch only more than 3 characters name from the given list

l1= ["ram","ramesh","priyansh","krisyansh","rahi"]

l2 =[name for name in l1 if len(name)>3]
print(l2)