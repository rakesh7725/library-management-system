#(1). Enter any three number of run at time and find out largest number? using only if statement?


'''a = int(input("Enter the first number:"))
b = int(input("Enter the second number:"))
c = int(input("Enter the third number:"))
large = a
if(b>large):
    large=b
if(c>large):
    large=c
    print("Largest=",large)'''
    
    


# (2).Enter any 3 sides of triangle at run time and find out this triangle is Equilateral or 
# scatene or Isoselese? Using only if statement?

'''a = int(input("enter any side:"))
b = int(input("enter any side:"))
c = int(input("enter any side:"))
if(a==b and b==c):
    print(" Triangle Equilateral")
if(a!=b and b!=c and c!=a):
    print("Triangle Scalene")
if((a==b and b!=c)or (b==c and c!=a)or(a==b and c!=b)):
    print("Triangle Isoselese")'''
    
    
# (3).  Enter any character at run time and find out this character is capital letter or small 
# letter or number or special symbole? using only if statement?

'''ch = input("Enter the Alphabet:")
ch=ord(ch)
if(ch>=65 and ch<=90):
    print("Capital letter")
if(ch>=97 and ch<=122):
    print("Small letter")
if(ch>=48 and ch<=57):
    print("Number")
if((ch>=33 and ch<= 47)or(ch>=58 and ch<= 64)or(ch>=123 and ch<= 126)):
    print("Special Simbole")
'''


# if....else statement useing

#(4). Enter any number at a run time check the Even or Odd number? using if....else statement?

'''num = int(input("Enter the number:"))
if(num%2==0):
    print("Even number")
else:
    print("Odd number")'''
    
    
# (5). Enter any year at a run time and check this year leep lear or not leep year? Using if....else statement?

'''year = int(input("Enter any year:"))
if(year%4==0):
    print("Is Leap Year")
else:
    print("Not Is Leap year")'''
    
    
# (6). Enter any Alphabet at run time and create reverse case program? i.e. capital letter to samll letter and
# small letter to capital letter Using if... else statement?

'''ch = ord(input("Enter the Character:"))
if(ch>=65 and ch<=90):
    ch = ch + 32
else:
    ch = ch - 32
print(chr(ch))'''


# (7). Enter basic salary of an Employee find out DA, HRA, TA & Net salary


'''basic = int(input("Enter the basic salary:"))
if(basic>=35000):
    da = basic * 20 / 100
    hra = basic * 10 / 100
    ta = basic * 5 / 100
else:
    da = basic * 5 / 100
    hra = basic * 10 / 100
    ta = basic * 2 / 100
ns = basic + da + hra + ta
print("Basic Salary=",basic,"\nDA=",da,"\nHRA=",hra,"\nTA=",ta,"\nNetSalary=",ns)'''

# (8). Enter any three number at a run time and display all even number. and total even number?

'''i = 1
esum = 0
even = []
while(i<=10):
    n = int(input("Enter any number:"))
    if(n%2==0):
        even.append(n)
        esum = esum + n
    i+=1
print("Even number",even,"\n total even=",esum)'''


# (9). Enter any three number at a run time and display all odd number. and total odd number?

'''i = 1
osum = 0
odd = []
while(i<=10):
    n = int(input("Enter any number:"))
    if(n%2==1):
        odd.append(n)
        osum = osum + n
    i+=1
print("Odd numbar=",odd,"\ntotal odd=",osum)'''


# even and odd display and total even or odd number

'''i = 1
esum=osum=0
even=[]
odd=[]
while(i<=10):
    n=int(input("Enter any number:"))
    if(n%2==0):
        even.append(n)
        esum = esum + n
    else:
        odd.append(n)
        osum = osum + n
    i+=1
print("Even number=",even,"\nTotal number=",esum)
print("odd number=",odd,"\nTotal number=",osum)'''

# Display all number between 1 to 100 in horizental using while loop?

'''i = 1
while(i<=100):
    print(i,end=' ')
    i+=1'''
