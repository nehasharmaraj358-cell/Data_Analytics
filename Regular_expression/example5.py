import re

records = "cat rat mat fat"

result = re.findall("at",records)
print(result)