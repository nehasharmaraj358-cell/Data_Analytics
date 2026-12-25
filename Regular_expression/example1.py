"""
regular expression :

  whenever we want to perform searching, filtering kind of operation
   on string we can use regular expression 
    
    In python we have re module
    
    using of re module we can perform regular expression like search , match
     and ,many more.
     
     """

import re

text = "python is more popular programming language"

result = re.search("python",text)
print(result)

result = re.search("most",text)
print(result)

print(result.start())
print(result.end())

print(result.group())