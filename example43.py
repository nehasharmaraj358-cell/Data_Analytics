def addition (**kwargs):
    for k,v in kwargs.items():
        print(f"{k} = {v}")

addition(name = "neha", subject= "python", score = 85)