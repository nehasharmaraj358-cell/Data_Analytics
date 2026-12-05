f = open("file1.py", "r")
 #data = f.read()
#print(data)

data = f.readlines()
print(data)

print(f"no. of lines in file : {len(data)} ")