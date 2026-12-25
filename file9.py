"""
csv : comma separated value
"""
import csv

data = [
    ["id","name", "subject", "score", "city"],
    [1,"neha", "python", 87,"ahmedabad"],
    [2,"priyanka","java",90,"rajkoy"],

]

with open ("mycsv.csv", "a") as f :
    writer = csv.writer(f)
    writer.writerows(data)

print("successfully file created")