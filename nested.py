"""
when we want to call multiple condition inside the another if statement
its called nested if statement

syntax:

if condition:
  statment
  if condition:
    statment
  else:
   statemnt
else:
  if condition:
statemnt
else:
statemnt

 """

db_email = "admin@gmail.com"
db_password = 12345
db_username = "admin"

u_email = input("enter your email:")
u_password = int(input("enter your password:"))

if u_email == db_email:
    if u_password == db_password:
        print(f"welcome{ db_username}")
    else:
        print("invalid password")
else:
    print("invalid email")