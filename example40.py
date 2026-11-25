def greetings(time):
    if time == "12am - 4am":
        print("good night")
    elif time == "4am - 12pm":
        print("good morning")
    elif time == "12pm - 4pm":
        print("good afternoon")
    elif time == "4pm- 8pm":
        print("good evening")
    else:
        print("good night")


greetings("12am - 4am")
greetings("4am - 12pm")
greetings("12pm - 4pm")
greetings("4pm - 8pm")
greetings("8pm - 12am")