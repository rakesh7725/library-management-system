#(1). function with no arguments and no return value?

'''def add():
    "Addition of two nos."
    a = int(input("Enter a value of a:"))
    b = int(input("Enter a value of b:"))
    c = a + b
    print("Add=",c)
add()
print("Hello Rakesh")
add()'''

#(2). function with arguments and no return value?

'''def add(a,b):
    "Addition of two nos"
    c = a = b
    print("Add=",c)
add(22,77)
print("welcome")
add(77,88)'''

# dnyamic

'''def add(a,b):
    "Addition of two nos."
    c = a + b
    print("Add=",c)
x = int(input("Enter value of x:"))
y = int(input("Enter a value of y:"))
add(x,y)
print("hello rakesh")
add(x,y)'''

#(3). function with argument andwith return value?
''''
def add(a,b):
    "Adddition of two nos."
    c = a + b
    return c
x = int(input("Enter a value of x:"))
y = int(input("Enter a value of y:"))
result = add(x,y)
print("Add",result)
print("Welcome")
print("Add",result)'''

#(4). function with no argument with return value?

'''def add():
    "Addition of two nos."
    a = int(input("Enter a value of a:"))
    b = int(input("Enter a value of b:"))
    c = a + b
    return c
result = add()
print("Add=",result)
print("welcome")
print("Add=",result)'''

# Function Assignment 
#(1). Enter any number at run time and check display table of this number. between 1 to 10?
#      Using with arguments and no return value?

'''def table(a,b):
    "Table print number."
    n = int(input("Enter any number:"))
    print([a * n for a in range(1,11)])
table(1,2)'''

#(2). Enter any number.at run tme and check this number.Is even number or odd number.?
#     Using function with no argument and with return value?

'''def num():
    "Check this even or odd number."
    if n % 2==0:
       print("Even number:",n)
    else:
        print("Odd number=",n)
        return n 
n = int(input("enter any number:"))
num()'''

#(3). Enter any number. at run time and display cube of this number? using function with argument
#     and return value?

'''def cube(n):
    "cube of number"
    result = n ** 3
    return result
n = int(input("Enter any number:"))
result = cube(n)
print(result)'''

#(4). Enter any nos. at run time and display square of this nos.? Using function with agument and 
#      with return value?

'''def cube(n):
    "Square of number."
    s = n ** 2
    return s
n = int(input("Enter any number:"))
result = cube(n)
print(result)'''

#(5). Display a all even nos. between 1 to 100 in hoizenatl? Using function with no 
#      argument and no retrun value?

'''def even():
    "Even number of 1 to 100."
    for i in range(2,100,2):
        print(i,end=' ')
even()'''

#(6). Display a all odd nos. between 1 to 100 in hoizenatl? Using function with no 
#      argument and no retrun value?

'''def odd():
    "Odd number of 1 to 100."
    for i in range(1,100,2):
        print(i,end=' ')
odd()'''

#(7). Enter any nos. at run a time and display Factorial of this no.? Using function
#     with argument and with return value?

'''def factorial(n):
    "Factorial this number."
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact
n = int(input("Enter the number:"))
result = factorial(n)
print(result)'''

#(8).Enter any nos. at run time and display fibnocci series? Using function with argument
#    and no return value?

'''def fiboncci(n):
    "Fibnocci series"
    a = 0
    b = 1
    for i in range(n):
        print(a,end=' ')
        c = a + b
        a = b
        b = c
n = int(input('enter any number:'))
fiboncci(n)'''

#(9). Enter ny no at run time and check this nos. is prime nos.? Using fnction with argument &
#     no return value?

'''def prime_no(n):
    count = 2
    while(count<n):
        if(n%count==0):
            print(n,"Not prime number")
            exit()
        count+=1
    print(n,"prime number")
m = int(input("Enter any number:"))
prime_no(m)'''

#(10). 


    