# Single Inheritance
'''class Date():
    def date(self):
        return"30/9/2026"
class Time(Date):
    def time(self):
        return"4:28"
tm = Date()
print("Currect Date",tm.date())
t = Time()
print("Currect Time",t.time())'''

# Multiple Inheritance

'''class Mother():
    def mother(self):
        self.mname = input("Enter mname:")
class Father():
    def father(self):
        self.fname = input("Enter fname:")
class Child(Mother,Father):
    def parent(self):
        print("Mother Name",self.mname)
        print("Father Name",self.fname)
ch = Child()
ch .mother()
ch.father()
ch.parent()'''

# Multiplevel Inheritance

'''class Grandfather():
    def ownHouse(self):
        print("Grandfather's House")
class Father(Grandfather):
    def ownBike(self):
        print("Father's Bike")
class Child(Father):
    def ownBook(self):
        print("Child's Book")
ch = Child()
ch.ownHouse()
ch.ownBike()
ch.ownBook()'''

# Hierachical Inheritance

class Parent():
    def fun1(self):
        print("This is parent class method")
class Child1(Parent):
    