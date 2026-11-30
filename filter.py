"""
filter : when  we want to perform specific  operations and filter out specific values
 from the given iterator we have inbuilt function name as filter

 same like map filter syntax is

 value = filter(functionname, iterator)

"""

#with using regular function and without using filter

username_list = ["neha", "priyanka", "palak", "nancy", "reena"]

valid_userList = []

def validName():
    for name in username_list:
        if len(name) > 4:
            valid_userList.append(name)

validName()
print(valid_userList)


#with using regular function and filter function

def validName2(name):
    if len(name) >4:
        return name
result  = list(filter(validName2, username_list))
print(result)

#with using lambda function and filter function

result = list(filter(lambda name : len(name)> 4, username_list))
print(result)

