# RetangleArea(length*width)

''' length = float(input("Length:"))
width = float(input("width:"))
area = length * width
print("RetangleArea=",area) '''

# Map library ka use karke bade programo ko chhota kar sakte hai 

'''l,w =map(int,input("Enter any l & w:").split())
print("Area 0f rectangle=",l * w) '''

# Even / Odd Number

'''num = int(input("Enter the number:"))
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")'''
    
# Enter of redius at run time and find out area of cricle

''' radius = int(input("Enter the radius Number:"))
area = 3.14 * radius * radius
print("Area of cricle=",area) '''

# Map 
'''r,r = map(float, input("Enter any redius:").split())
print("Area 0f rectangle=", 3.14 * r * r) '''


# Enter any side at run time and find out area of squear

''' side = int(input("Enter the side of squear:"))
area = side * side
print("Area of squear",area) '''

# Map

'''s, = map(int,input("Enter any side:").split())
print("Area of squear=",s*s)'''


# Enter any no.at run time and find out of cube this no.

''' num = int(input("Enter any number:"))
print("Cube=", num * num * num) '''

# Enter any based height at run time and find out area trinagle

''' base = int(input("Enter of the base number:"))
height = int(input("Enter of the height number:"))
area = (base * height)/2
print("Area of tringle",area) '''

# map

'''b,h = map(int, input("Enter any b & h:").split())
print("Area of tringle=",b * h)'''

# Enter any difference subject marks at run time and out aggregate
# marks and average? each subject out of 100 marks

''' english = float(input("Enter the English marks:"))
hindi = float(input("Enter the Hindi marks:"))
math = float(input("Enter the Math marks:"))
science = float(input("Enter the Science marks:"))
computer = float(input("Enter the Computer marks:"))

total = english + hindi + math + science + computer
average = total/5
print("Total=",total)
print("Average marks=",average) '''

# Map

'''m1,m2,m3,m4,m5 = map(float, input("Enter the marks:").split())
print("Aggerate marks=",(m1+m2+m3+m4+m5), "\n average=",(m1+m2+m3+m4+m5)/5)'''


# Enter any basic salary of n Empoloyee at run time and DA, HRA,
# TA & net salary? DA = 10 % , HRA = 20 % and TA = 5 %  find out net salary

''' bs = int(input("Enter the basic Salary:"))

da = 0.1 * bs
hra = 0.2 * bs
ta = 0.05 * bs

ns = bs + da + hra + ta 
print("Basic Salary=",bs, "\nDA=",da,
      "\nHRA=",hra, "\nTA=",ta, "\nNet Salary=",ns) '''
      
# Map
'''bs = int(input("Enter the Basic Salary:"))
print("da=",0.1*bs,"\nhra=",0.2*bs,"\nta=",0.5,"\nNetSalary=",bs+0.1*bs+0.2*bs+0.05*bs)'''
 
      

# Enter any number of day at run time and fund out many year,how many months and how many remaininig day

'''days = int(input(" Enter the day number:"))

year = days // 365
remaining_days = days % 365

month = remaining_days // 30
day = remaining_days % 30
print("Years=",year)
print("Months=",month)
print("Remaining_days=",day) '''


'''days = int(input("Enter the days number:"))
print("year=",days//365,"\nday=",(days%365)//30,"\nRemaining Days=",(days%365)%30)'''


# Enter any temp at run time in fohrenheit and convert into celcium ?  celsium = (fahrenheit - 32) * 5 / 9

''' fahrenheit = int(input("Enter the fahrenheit number:"))

celsium = ( fahrenheit - 32)*5 / 9
print("Celsium=",celsium) '''


# Enter any temp at run time celsium and convert into fahrenheit? fahrenheit = ( celsium * 9 / 5) + 32

'''celsium = int(input("Enter the celsium number:"))
fahrenheit = (celsium * 9 / 5) + 32
print("Fahrenheit=",fahrenheit)'''

# Check the Even and Odd Number

''' num = int(input("Enter the number:"))

if num % 2 == 0:
 print("Even")
else:
    print("Odd") '''

# Largest Number

'''a = 10
b = 67
if a < b:
 print(a)
else:
    print(b)'''
    
    
# Check the weather number Positive , Nigative and Zero

'''num = int(input("Enter the number:"))

if num > 0:
 print("Positve Number")
elif num < 0:
    print("Nigative Number")
else:
    print("Zero")'''
    
# Check the Laegest Number

'''num1 = int(input("Enter the Number : "))
num2 = int(input("Enter the Number : "))


if num1 > num2 :
    print("Largest Number=",num1)
else:
     print("Largest Number=",num2)'''
     
     
# Write the program to find the largest among three number

'''Num1 = float(input("Enter the first Number:"))
Num2 = float(input("Enter the second Number:"))
if Num1 > Num2:
    print(" Num1 Largest Number")
else:
    print("Num2 Largest number")'''
    
    
# Smallest Number

'''a = int(input("Enter the first number:"))
b = int(input("Enter the second number:"))
if a < b:
    print("a is smallest")
else:
    print("b is smallest")'''
    
    
#  Using a temprory variable

'''a = int(input("Enter the First Number:"))
b = int(input("Enter the Second Number:"))

c = a
a = b
b = c

print("First Number=",a)
print("Second Number",b)'''

# without using third variable

'''a = int(input("Enter the first number:"))
b = int(input("Enter the second number:"))

a,b, = b,a
print("First Number=",a)
print("Second number",b)'''

# Factorial program in for loop

'''num = int(input("Enter the number:"))

fact = 1

for i in range ( 1 , num + 1 ):
    fact = fact * i
    
print("Factorial=",fact)'''


# While loop

'''num = int(input("Enter a number:"))

fact = 1
i = 1

while i <= num:
    fact = fact * i 
    i = i + 1

print("Factorial=",fact) '''



# . isalnum()

'''str1="Welcome to python programing"
str2="python programing3.14.6"
str3="pythonprograming314"
str4="pythonprograming"
str5="123456789876543"
str6="pythonprograming$"
print(str1.isalnum())
print(str2.isalnum())
print(str3.isalnum())
print(str4.isalnum())
print(str5.isalnum())
print(str6.isalnum())'''


# . isalpha()

'''str1="Welcome to python programing"
str2="python programing3.14.6"
str3="pythonprograming314"
str4="pythonprograming"
str5="123456789876543"
str6="pythonprograming$"
print(str1.isalpha())
print(str2.isalpha())
print(str3.isalpha())
print(str4.isalpha())
print(str5.isalpha())
print(str6.isalpha())'''

# .isdigit()

'''str1="Welcome to python programing"
str2="python programing3.14.6"
str3="pythonprograming314"
str4="pythonprograming"
str5="123456789876543"
str6="pythonprograming$"
print(str1.isdigit())
print(str2.isdigit())
print(str3.isdigit())
print(str4.isdigit())
print(str5.isdigit())
print(str6.isdigit())'''


# .islower()

'''str1="Welcome to python programing"
str2="python programing3.14.6"
str3="pythonprograming314"
str4="pythonprograming"
str5="123456789876543"
str6="pythonprograming$"
print(str1.islower())
print(str2.islower())
print(str3.islower())
print(str4.islower())
print(str5.islower())
print(str6.islower())'''


# .isupper()

'''str1="Welcome to python programing"
str2="PYTHON PROGRAMING"
str3="pythonprograming314"
str4="pythonprograming"
str5="123456789876543"
str6="Pythonprograming$"
print(str1.isupper())
print(str2.isupper())
print(str3.isupper())
print(str4.isupper())
print(str5.isupper())
print(str6.isupper())'''


# .isspace()

'''str1="Welcome to India"
str2="               "
print(str1.isspace())
print(str2.isspace())'''

# . Swapecase

'''str1="Welcome To Python Programing"
print(str1.swapcase())'''


# .lstrip()

'''str1="         Hello Rakesh         "
str2="######## Hello World $$$$"
print(str1.lstrip())
print(str2.lstrip("#"))'''


# .rstrip()

'''str1="         Hello Rakesh         "
str2="######## Hello World $$$$"
print(str1.rstrip())
print(str2.rstrip("$"))'''


# .strip()
'''
str1="         Hello Rakesh         "
str2="######## Hello World $$$$"
print(str1.strip())
print(str2.strip("#,$"))'''


# conditional Statement

'''(if)
syntax:  if condition
            statement '''

'''age = 20
if age >= 18:
    print("You can vote")'''
    

'''age = int(input("Enter the age "))
if age >= 18:
    print("You can vote")'''
    
    
# if-else
''' syntax:  if condition
                statement
        else:
            statement '''
            
'''age = 20
if age >= 18:
    print("Eligible for voting")
else:
    print("you can not boting" )'''
    
'''age = 17
if age >= 18:
    print("Eligible for voting")
else:
    print("you can not boting" )'''

'''age = int(input("Enter the age:"))
if age >= 18:
    print("You can vote")
else:
    print("You can not vote")'''


# if-elif-else

'''marks = 98
if marks >= 90:
    print("Gread A")
elif marks >= 80:
    print("Gread B")
elif marks >= 60:
    print("Gread C")
else:
    print("fail")'''

'''marks = float(input("Enter the marks number:"))
if marks >= 90:
    print("Gread A")
elif marks >= 80:
    print("Gread B")
elif marks >= 60:
    print("Gread C")
else:
    print("Fail")'''


# Nasted if Statement

'''age = 22
citizen = True
if age >= 18:
    if citizen:
        print("You can vote")'''

'''age = int(input("Enter the age:"))
citizen = True
if age >= 18:
    if citizen:
        print("You can vote")'''
    

# Fass ya Fail

'''marks = int(input("Enter the marks number:"))
if marks >= 33:
    print("Pass")
else:
    print("Fail")'''
    
# Positive,Nagetive and Zero
'''
num = int(input("Enter the number:"))
if num > 0:
    print("Positive number")
elif num < 0:
    print("Nagetive number")
else:
    print("Zero")'''
    
    
'''age = int(input("Enter the age:"))
if(age>=18):
    print("You can voting")
    print("Thanks for voting") '''
  

# 3 number the check largest number using if statement

'''a = int(input("Enter the first number:"))
b = int(input("Enter the second number:"))
c = int(input("Enter the third number:"))
if(a>b):
    print("A is largest")
if(b>a):
    print("B is largest")
if(c>b):
    print("C is largest")
'''
#(1). Enter any three number of run at time and find out largest number? using only if statement?


'''a = int(input("Enter the first number:"))
b = int(input("Enter the second number:"))
c = int(input("Enter the third number:"))
if(a>b):
    print("a is largest number:",a)
if(b>a):
    print("b is largest number:",b)
if(c>b):
    print("c is largest number",c)'''
# if(a==b , b==a ,c==a):
#     print("a,b & c both are equal")
    
    
# (2).Enter any 3 sides of triangle at run time and find out this triangle is Equilateral or 
# scatene or Isoselese? Using only if statement?


'''a = int(input("Enter the first number:"))
b = int(input("Enter the second number:"))
c = int(input("Enter the third number:"))
if(a>b and b>c):
    print("Equilateral")
if(a>b and a!=b):
    print("Isoselese")
if(b>a and b !=a):
    print("Isoselese")
if(c>b and c !=b):
    print("Isoselese")
if(a!=b and b!=a and c!=b):
    print("scatene")'''
    
    
    

# (3).  Enter any character at run time and find out this character is capital letter or small 
# letter or number or special symbole? using only if statement?

'''ch = input("Enter any character:")
if('A'<= ch <='Z'):
    print("Capital letter")
if('a'<= ch <='z'):
    print("Small letter")
if('0' <= ch <='9'):
    print("Number")'''
    
    
# if....else statement useing

#(4). Enter any number at a run time check the Even or Odd number? using if....else statement?

'''num = int(input("Enter the any number:"))
if(num%2==0):
    print("Even Number:",num)
else:
    print("Odd Number:",num)'''
        
        
# (5). Enter any year at a run time and check this year leep lear or not leep year? Using if....else statement?

'''years=int(input("Enter any year:"))
if(years % 400==0 or (years % 4 ==0 and years % 100 !=0)):
    print("Leep year")
else:
    print("Not Leep year")'''
    
    
# (6). Enter any Alphabet at run time and create reverse case program? i.e. capital letter to samll letter and
# small letter to capital letter Using if... else statement?

'''ch1=input("Enter the any ch1:")
if(ch1>='A' and ch1<='Z'):
    print(ch1.lower())
else:
    print(ch1.upper())'''
    
# (7). Enter basic salary of an Employee find out DA, HRA, TA & Net salary

'''basic = 35000
if(basic>35000):
    da = basic * 20 / 100
    hra = basic * 10 / 100
    ta = basic * 5 / 100
else:
    da = basic * 5 / 100
    hra = basic * 10 / 100 
    ta = basic * 2 / 100
netsalary = basic + da + hra + ta
print("Basic Salary=",basic)
print("Da=",da)
print("HRA=",hra)
print("TA=",ta)
print("Net-Salary=",netsalary)'''

# Ternery operator statement : ternery operartor is a short form of if...else. 
# It is used when we have one condition and two possible result

'''age = int(input("Enter the age:"))
result = "Adult" if age>=18 else"Minor"
print(result)'''


'''num = int(input("Enter the number:"))
result = "Even" if num%2==0 else"Odd"
print(result)'''

'''num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))
result = " num1 largest" if num1>=num2 else"num2 largest"
print(result)'''

'''marks = int(input("Enter is a marks number:"))
result = "pass" if marks>=35 else"Fail"
print(result)'''

