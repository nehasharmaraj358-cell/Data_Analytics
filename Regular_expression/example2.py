"""
search and match both return same kind of output but search
 check entire string and match check first index position
 
 """

import re 
text = "my python programming language"

result = re.match("python",text)
print(result)

result = re.search("python",text)
print(result)

result = re.match("my",text)
print(result)

