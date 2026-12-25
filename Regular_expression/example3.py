"""
re.findall():  it can check entire striing
"""

import re

text = " my python programming language is most powerfull python"

result = re.findall("python", text)
print(result)