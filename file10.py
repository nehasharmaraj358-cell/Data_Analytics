import csv 
with open("dynamic.csv", "a") as f:
    writer = csv.writer(f)

    writer.writerow(["ID","EMPLOYEE", "DEPARTMENT", "CITY"])

    for i in range(1,4):
        id = int(input("enter id :"))
        employee_name = input("enter a employee name :")
        department_name = input("enter a department name :")
        city = input("enter a city name:")

        writer.writerow([id, employee_name, department_name, city])

print("successfully file created !")
f.close()
