#(1). display all even number between 1 to 100 in horizental using for loop?

'''for i in range(2,100,2):
    print(i,end=' ')'''

#(2). Display all odd number between 1 to 100 in horiental using for loop?

'''for i in range(1,100,2):
    print(i,end=' ')'''

#(3). Enter any number. at run time and display of this number between 1 to 20? using for loop?
#     in the formate 2*1=2,2*2=4

'''n = int(input("Enter any number:"))
for i in range(1,11):
    result = n * i
    if result > 100:
        break
    print(n,"*",i,"=",result)'''

# Enter any number at run time and display factorial number? this formate 4*3*2*1=24 using for loop?

'''n = int(input("Enter any number:"))
fact = 1
for i in range(1,n + 1):
    fact = fact * i
    if i<n:
        print(i,end="*")
    else:
        print(i,end="=")
print(fact)'''

#(5). Enter any number at a run time check this number is prime number or not prime number ? for loop?

'''n = int(input("Enter any number:"))
if(n<=1):
    print("Not prime number")
else:
    for i in range(2 , n):
        if n % i == 0:
            print("Not prime number")
            break
    else:
            print("prime number")'''

#(6).Enter any number at a run time and display fibonacci series using for loop?

'''n = int(input("Enter any number:"))
a = 0
b = 1
for i in range(n):
    print(a,end=' ')
    c = a + b
    a = b
    b = c'''

#(7). Enter any number 10 number . at a run time display total of all this numbers and averrage using for loop?

'''total = 0
for i in range(10):
    n = int(input("Enter any number:"))
    total = total + n
averrage = total / 10
print("Averrage",averrage)
print("Total",total)'''

#(8). Enter any 10 number at a run time display total of all even number total of all even number?
'''i = 1
esum = 0
even = []
for i in range(10):
    n = int(input("Enter any number:"))
    if(n%2==0):
        even.append(n)
        esum = esum + n
print("Even number",even,"\nTotal even ",esum)'''

#(9). Enter any 10 number at a run time display total of all even r odd number of all even or odd number?
'''i = 1
esum = osum = 0
even = []
odd = []
for i in range(10):
    n = int(input("Enter any number:"))
    if(n%2==0):
        even.append(n)
        esum = esum + n
    else:
        odd.append(n)
        osum = osum + n
print("Even Number",even,"\nTotal Even",esum)
print("odd Number",odd,"\nTotal odd",osum)'''

#(10). Display all numbers between 1 to 100 in horizental using for loop?

'''for i in range(1,100):
    print(i,end=' ')'''