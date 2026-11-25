quiz = {
  1 : {
      "ques" : "what is most popular programming language??",
        "ans": "python programming"  },
  2 : {
      "ques" : "who is the prime minister of india??",
      "ans" : "narendra modi"
  },

 3 : {
     "ques" : "full form of html",
      "ans" : "hypertext markup language" }
}

###print(quiz[1])

for i in range(1,len(quiz)+1):
    print(i)
    print(f"ques.  ({i})  {quiz[i]["ques"]}")
    ans= input("enter your answer :")

    if ans == quiz[i]["ans"]:
        print("correct answer")
    else:
        print("wrong answer ")