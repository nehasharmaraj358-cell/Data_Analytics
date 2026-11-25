student = {
    "name" :"neha",
    "subject" : "python",
    "score" : 89
}
print(student.keys())
print(student.values())
print("---")

for k in student.keys():
      print(k)

      print("---")
for v in student.values():
      print(v)

      print("-----")

for k,v in student.items():
       print(f"{k}={v}")