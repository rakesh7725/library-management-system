
'''Decorators:- 
Decorators are one of the most helpful
and powerful tools of Python. These are 
used to modify the behavior of the function.

Decorators provide the flexibility to wrap
another function to expand the working of
wrapped function, without permanently
modifying it.

In Decorators, functions are passed as an
argument into another function and then
called inside the wrapper function.

It is also called meta programming where a
part of the program attempts to change
another part of program at compile time'''

'''In Python 3 types of Methods & 2
types of Variables in inside of class:-

1. Instance Method
2. Class Method
3. Static Method

A. Instance Variable:-
   A variable that is defined inside a method and
   belongs only to the current instance of a class.

B. Class Variable:-
   A variable that is shared by all instances of a
   class. Class variables are defined within a class
   but outside any of the class's methods.

Method:- A special kind of function that is defined
        in a class definition.

In Python predefined inbuilt decorators are :-

1. @classmethod decorator
2. @staticmethod decorator'''

# Decorator program

'''def my_deco(fun):
    def date_time():
        import time
        print(time.ctime())
        fun()
    return date_time
@my_deco
def login():
    print("Loging successfully")

@my_deco
def registor():
    print("registor successfully")

@my_deco
def profile():
    print("this is my profile ")
login()
registor()
profile()'''

# A simple class & object programming

'''class student():
    # Getter method
    def get_data(self):
        self.rollno = int(input("Enter rollno:"))
        self.name = input("Enter name:")
    # setter method
    def put_data(self):
        print("Rollno=",self.rollno)
        print("Name=",self.name)
obj = student()
obj.get_data()
obj.put_data()'''

# contrucator & construcator
''' two type of constructor
   (1) default constructor
   (2) parameterized constructor
'''

# default 

'''class Calc():

    def __init__(self):
        self.a = 90
        self.b = 45
    def add(self):
        print("Add=",self.a + self.b)
    def sub(self):
        print("Sub=",self.a - self.b)
c = Calc()
c.add()
c.sub()'''

# parametrized

'''class calc():

    def __init__(self,x,y):
        self.a = x
        self.b = y
    def add(self):
        print("Add=", self.a + self.b)
    def sub(self):
        print("Sub",self.a - self.b)
s = calc(123,786)
s.add()
s.sub()'''

# Class method and class variable

'''class Calc():
    a = 20
    b = 50
    @classmethod
    def add(self):
        print("Add=",self.a + self.b)
    def sub(self):
        print("Sub=",self.a - self.b)
R = Calc()
Calc.add()
R.add()
Calc.sub()
R.sub()
'''

# @classmethod 

'''class Calc():
    a = 20
    b = 50
    @classmethod
    def add(self):
        print("Add=",self.a + self.b)
    @classmethod
    def sub(self):
        print("Sub=",self.a - self.b)
R = Calc()
Calc.add()
R.add()
Calc.sub()
R.sub()'''

# @staticmethod

'''class Calc():
    @staticmethod
    def add(a,b):
        print("Add=",a+b)
    @staticmethod
    def sub(a,b):
        print("Sub=",a - b)
c = Calc()
Calc.add(20,888)
c.add(123,456)
Calc.sub(345,12)
c.sub(1000,121)'''

