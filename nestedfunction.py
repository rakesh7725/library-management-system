# Nested function

'''def outer_function():
    a = 30
    def inner_function():
        a = 20
        print("Inner Function=",a)
    inner_function()
    print("Outer Fuction=",a)
outer_function()'''

# Nonlocal variable

'''def outer_function():
    a = 22
    def inner_function():
        nonlocal a
        a = 10
        print("Inner Function=",a)
    inner_function()
    print('Outer Function=',a)
outer_function()'''

# High Order Function:- 3 type of high order function.
# (1) map() , (2) filter() , (3).reduce

# (1) Uses of map() high order funcion

'''li = ['Aman','Rakesh',"Suraj",'Kamlesh','Pankaj','Raj']
print(tuple(map(len,li)))
# ham map() ka use karke max,min upper,lower,swapcase nikal sakte hai
print(tuple(map(max,li)))
print(tuple(map(min,li)))
print(tuple(map(str.upper,li)))
print(tuple(map(str.lower,li)))
print(tuple(map(str.swapcase,li)))'''

# Square or cube program

'''def square(x):
    return x*x
def cube(x):
    return x*x*x
#li = [2,3,4,5,6,7,8,9,10]
#print(list(map(cube,li)))
print(tuple(map(square,range(1,21,2))))
print(tuple(map(cube,range(1,21,2))))'''

# Uses of filter() high order of function

'''def check(n):
    if(n%2==0):
        return True
    else:
        return False
#print("Even number=",check(2))
#print("Odd number=",check(5))
li = [1,2,3,4,5,6,7,8,9,10]
print(tuple(filter(check,li)))'''

# Odd number

'''def check(n):
    if(n%2==1):
        return True
    else:
        return False
#print("Even number=",check(2))
#print("Odd number=",check(5))
li = [1,2,3,4,5,6,7,8,9,10]
print(tuple(filter(check,li)))'''


