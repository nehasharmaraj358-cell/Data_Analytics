import os

if os.path.exists("myfolder"):
    print("folder already exists")
else:
     print("need to create  new folder")
     os.mkdir("myfolder")