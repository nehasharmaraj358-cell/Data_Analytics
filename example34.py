book = {
    "title" :  "become a python developer ",
    "description" : " tops 10 tips and tricks for python  developer " ,
    "publication year" : 2026,
    "price" : 150.50

}

print(book)
# access key wise value 

print(book["publication year"])
print(book.get("price"))

#update dict

book["publication year"] = 2027
print(book)