"""
generator generate value as per need
"""
def mygenerator():
    return 1
    return 2
    return 3

result = mygenerator()
print(result)

def mygenerator2():
    yield 1
    yield 2
    yield 3

result = mygenerator2()

print("-------------------")
print(next(result))
print(next(result))
print(next(result))
print(next(result))