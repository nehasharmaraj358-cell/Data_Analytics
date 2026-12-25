""" 
json file write
"""

import json
data = {
    "name" : "neha",
    "subject" : "python",
    "score" : 88, 
    "city" : ["ahmedabad", "mumbai"]

}

print(data)

with open("JSON-file2.json", "a") as f :
    json.dump(data, f , indent= 5)

print("successfully file created !!")

f.close()