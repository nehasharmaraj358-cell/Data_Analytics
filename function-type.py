"""
local variable : we can access inside the function block
 global variable:  we can accses variable from anywhere in program
  """
score = 0
  
def addScore():
 score = 10
 print(score)

addScore()

print(score)
