# Nasted if...else statement
'''
syntax:

if(condition1)
  if(condition2)
   statement1
else:
    statement2
else:
    if(condition3)
    statement3
    else:
        statement4
'''
'''a = int(input("Enter the first number:"))
b = int(input("Enter the second number:"))
c = int(input("Enter the third number:"))
if(a>b):
   if(a>c):
       print("A is greater",a)
   else:
       print("c is greater",c)
else:
    if(b>c):
        print("B is greater",b)
    else:
        print("C is greater",c)'''
        
# (1) Incorence company:
             # A.Driver Married
             #  B.Driver unmarried ,Male age>30
             # c. Driver Unmarried,Female age>25
   # print driver Is Insurence and Driver is not Insurence
   
'''married = input("Are you married?(yes/no):") 
gender  = input("Your are gender(Male/Female):")
age = int(input("Enter your age:")) 
if(married=="yes"):
    print("Driver are Insurence")
else:
    if(gender=="Male"):
        if(age>30):
            print("Driver are Insurence")
        else:
            print("Driver are not Insurence")
    else:
        if(age>25):
            print("Driver are Insurence")
        else:
            print("Driver are not Insurence")
'''

# if...elif...else statement

'''syntax:
    if(condition1)
       statement1
    elif(condition2)
        statement2
    elif(condition3)
        statement3
    else(condition4)
        statement4
    else:
        statement5'''
        
# program if..elif...else statement

'''marks = int(input("Enter the marks number:"))
if(marks>90):
    print("A Gread")
elif(marks>80):
    print("B Gread")
elif(marks>60):
    print("C Gread")
elif(marks>40):
    print("D Gread")
else:
    print("Fail")'''
    
# Enter any alphabet at run time capital letter or small letter & check this
#  alphabet is Vowel or consonant? using if...elif...else statement?

'''ch = input("Enter the alphabet:")
if(ch=='a'or ch=='A'):
    print("Vowel")
elif(ch=='e' or ch=='E'):
    print("Vowel")
elif(ch=='i' or ch=="I"):
    print("Vowel")
elif(ch=='o' or ch=='O'):
    print("Vowel")
elif(ch=='u' or ch=='U'):
    print("Vowel")
else:
    print('Consonant')'''
    
    
# Enter the any two number at run time & also enter a operator at a run time like(+,-,*,/,%)
# and if we enter + operator the addition of there two number & number ? Using if..elif..else statement

'''num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))
print(" 1 Addition (+)")
print("2 Subtreaction (-)")
print("3 Multiplecation (*)")
print("4 Division (/)")
print("5 equal (=)")

choise = input("Enter your choise(1/2/3/4/5) ")

if choise=='1':
    print(num1 + num2)
elif choise=='2':
    print(num1 - num2)
elif choise=='3':
    print(num1 * num2)
elif choise=='4':
    print(num1 / num2)
elif choise=='5':
    print(num1 % num2)
else:
    print("Invalid choise")'''


# Match...case statement : introdues in python[3.10]

'''
syntax:
match experession
    case 1:
       statement1
    case 2:
            statement2
    case3:
           statement1
    case3:
           statement1
    case 4:
            statement4
    case 5:
               statement5
'''

# Match case program

'''ch = input("Enter the alphabet:")

match ch:
    case 'a':
        print("Vowel")
    case 'A':
            print("Vowel")
    case 'e':
            print("Vowel")
    case 'E':
            print("Vowel")
    case 'i':
            print("Vowel")
    case 'I':
            print("Vowel")
    case 'o':
            print("Vowel")
    case 'O':
            print("Vowel")
    case 'u':
            print("Vowel")
    case 'U':
            print("Vowel")
    case _:
           print(ch,"Is a Consonant")'''
            
            
# Enter any two number at a run time also Enter a operator at a run(+,-,*,/,=)
# and if we enter Using match...case statement?

'''num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))
print("1.Addition (+)")
print("2.Subtract(-)")
print("3.Multiplication(*)")
print("4.Division(/)")

choice = input(" Enter your choice(1/2/3/4):")

match choice:
    case "1":
            print("1 Addition", num1 + num2)
    case "2":
            print("2 Subtraction",num1 - num2)
    case "3":
            print("3 Multiplextion",num1 * num2)
    case "4":
            print("4 Division",num1 / num2)
    case "5":
            print("5 Equal", num1 <= num2)
    case _:
        print("Invalid choise")'''
        

# Enter any alphabet at run time capital letter or small letter & check this alphabet is vowel
# or consonant? Using Ternary operator statement?

'''ch = input("Enter the alphabet:")
result = "Vowel" if ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u' or ch=='A' or ch=='E' or ch=='I' or ch=='O' or ch=='U' else("consonant") 
print(result)'''