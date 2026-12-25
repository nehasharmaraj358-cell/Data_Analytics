import re

data = "hello everyone my contact number is 9081575538"

result = re.findall("[0-90]+", data)
print(result)