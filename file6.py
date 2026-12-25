f = open("demofile.txt" , "a")

status =True

while status:
    subject = input("enter a subject name:")
    f.write("\n"+subject)
    choice = input("do you want to add more subject press y for yes and press n for no:")

    if choice == 'y' or choice == 'yes':
        status = True
    else:
        status = False

f.close()