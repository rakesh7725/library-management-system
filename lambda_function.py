  

'''In Python, anonymous function is a function that is defined without a name. 

Anonymous Functions are created by using a keyword "lambda".
Lambda takes any number of arguments and returns an evaluated
expression. Lambda is created without using the def keyword.

We use lambda functions when we require a nameless
function for a short period of time.

Lambda functions are used along with built-in functions
like filter(), map(),reduce() etc.

Syntax:
              lambda arg1,args2,args3,... :expression



High Order Functions with Lambda :-

filter( ) Function:-

The filter() method constructs an iterator from elements
of an iterable for which a function returns true. In simple words,
the filter() method filters the given iterable with the help of a
function that tests each element in the iterable to be true or not.

syntax : -
              filter(function, iterable)


map( ) Function:-

The map() function applies a given function to each item of 
an iterable (list, tuple etc.) and returns a list of the results.

syntax: -
             map(function, iterable)


reduce( ) Function:-

This function reduces a list into a single value by
combining elements via a supplied function.


syntax: -
             import functools
             functools.reduce(function, iterable)'''


# Using of lambda function

'''msg = lambda: print("Welcome to ducat")
msg()'''

'''result = lambda name : print("Hi " +name)
result("Rakesh")'''

# Enter any number and findout of cube any number? Using lambda function?

'''cube = lambda x : x**3
n = int(input("Enter any number:"))
print("Cube=",cube(n))'''

# Multeple using of parameter

'''add = lambda a,b,c: a+b+c
print("Add=",(12+6+99))'''

# lambda function using conditional statement?

'''large = lambda a,b: a if (a>b) else b
x = int(input("Enter value of x:"))
y = int(input("Enter value of y:"))
print("Largest=",large(x,y))'''

# Filter using of lambda function?

# check even number?

'''m = [1,5,4,6,8,11,3,12]
print(list(filter(lambda x:(x%2==0),m)))'''

# check odd number?

'''m = [1,5,4,6,8,11,3,12]
print(tuple(filter(lambda x:(x%2==1),m)))'''

# age>18

'''ages = [22,17,42,15,33,44,11,52]
print(list(filter(lambda x:(x>18),ages)))'''

# lambda function of using map() function?


# check even number?

'''m = [1,5,4,6,8,11,3,12]
print(tuple(map(lambda x:(x%2==0),m)))'''

# check odd number?

'''m = [1,5,4,6,8,11,3,12]
print(tuple(map(lambda x:(x%2==1),m)))'''


# age>18

'''ages = [22,17,42,15,33,44,11,52]
print(list(map(lambda x:(x>18),ages)))'''


