student_name = ["neha", "priyanka", "nancy", "reena","priyanshi"]

#without using map and lmbda function

updated_name = []
def changename():
    for name in student_name:
        updated_name.append(name.upper())

changename()
print(updated_name)

#with using map function

def changename (name):
    return name.upper()

result = list(map(changename, student_name))
print(result)


#with using map and lambda function

result = list(map(lambda name : name.upper(), student_name))
print(result)