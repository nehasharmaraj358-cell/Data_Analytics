"""
jumping statement

there are mainly 3 types :

1. break
2. continue
3. pass


-> break : break the Loop 
 syntax: break

-> continue : skip the statement\
syntax : continue

-> pass : nothing to display
syntax : pass
 """

for i in range(1,6):
    num = int(input("enter a number : " ))
    if num < 0 :
        break
    print(f"{num} is valid number " )