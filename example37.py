"""
expexted o/p

students = {
    101 : {
        "name" : "neha",
        "subject : "python"
    }
    102 : {
        "name" : "priya",
        "subject" : "java"
    }
}

"""

main_dict ={}
status = True
while status:
    sub_dict = {}
    roll_no = int(input("enter rollno. :"))
    name = input("enter name:")
    subject = input("enter a subject:")

    sub_dict["name"] = name
    sub_dict["subject"] = subject

    main_dict[roll_no] = sub_dict
    print(main_dict)




