class faculty:
    def __init__(self, name, department):
        self.name= name
        self.department = department

    def diplay (self):
        print(self.name)
        print(self.department)

class college (faculty):
    def __init__(self, collegename, faculty):
        self.collegename = collegename
        self.faculty = faculty

    def displayclginfo(self):
        print(self.collegename)
        print(self.faculty.name)
        print(self.faculty.department)

f1 = faculty("AAAA", "IT")

c1 = college("tops +",f1)
c1.displayclginfo()
