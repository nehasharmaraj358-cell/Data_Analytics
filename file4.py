"""
x : to create a blank file :
"""

import os
if os.path.exists("blank2.txt"):
    f = open("blank2.txt", "r")
    print("file opened !")

else:
    f = open("blank2.txt", "x")
    print("file created !")

f.close()