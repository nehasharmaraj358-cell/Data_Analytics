"""
json : javascript object notation

json which is represent by {} and []

json array and json object

json array = []
json object = {}

"""
import json

with open ("JSON-file.json","r") as f:
    data = json.load(f)
print(data)
print(data['name'])