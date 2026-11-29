"""
*args vs **kwargs :

*args : agruments as a parameter
**kwargs: key with agruments

args : tuple as a parameter
kwargs : dictionary as a parameter

"""

def addition(*args):
    sum = 0
    for element in args:
        sum += element

    print(sum)
    
addition(2,5,252,5,5,2)
