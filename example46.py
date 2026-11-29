subject_list = ["c language", "php", "python", "java"]

#with using map and lmbda function

result = list(map(lambda subject: len(subject), subject_list))
print(result)

result = list(map(lambda subject : (subject , len(subject)), subject_list ) )
print(result)