import os 
if os.path.exists("myfolder"):
    os.rmdir("myfolder")
    print("successfully folder remove !")
else:
    print("folder does not exists")