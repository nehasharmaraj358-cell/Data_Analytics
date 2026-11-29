"""
map function : map function perform specific option on each element
 AND iterate specific operations.

    student_score = [45,78,34,12,67]
 syntax: 
 result : map(function, iterator)
"""


#with normal function or regular function add +5

student_score = [ 45,78,34,12,67]

new_score =[]

def addnewscore():
 for score in student_score :
    updated_score = score+5
    new_score.append(updated_score)

    addnewscore()
    print(new_score)

#with using regular function and map function

student_score = [45,78,34,12,67]
new_score = []

def addscore(score):
 return score+5

result = list(map(addscore,student_score))
print(result)

#add +5 score with using map funciton and lambda function

student_score = [45,78,34,12,67]
new_score = []

result = list(map(lambda score : score +5,student_score))
print(result)