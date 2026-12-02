# print the number 1 se 10 tak

'''i = 1
while i<=50:
    print(i)
    i += 1'''
# End ka use kar ke ham horizental line me print kar sakte hai

'''i = 1
while(i<=10):
    print(i,end=' ')
    i+=1'''
    
'''i = 50
while i >= 1:
    print(i,end=' ')
    i -= 1'''
    
# write the program even number? using while loop?

'''i = 2
while(i<=50):
    print(i,end=' ')
    i += 2'''
    
# write the program odd number? using while loop?
'''i = 1
while(i<=30):
    print(i,end=' ')
    i += 2'''

    
# Sum of 1 to 10
'''i = 1
total = 0
while i<=199:
    total = total + i
    i += 1
print("Digit of sum =",total)'''

# Mulatipalecation table

'''n = int(input("Enter the number:"))
i = 1
while(i<=10):
    print(n*i,end=' ')
    i += 1
'''
    
# Count of digit of sum

'''n = int(input("Enter the number:"))
count = 0
while n > 0:
    n = n // 10
    count += 1
print("Digit of number",count)'''

# Reverse a number

'''n = int(input("Enter the number:"))
reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10
print("Reverse number=",reverse)'''

# 1 to 100 number divisible by 5 print  number?

'''i = 5
while(i<=100):
    print(i,end=' ')
    i += 5'''
    
    
# Factorial Nikalna

'''n = int(input("Enter the number:"))
fact = 1
i = 1C
while i <= n:
    fact = fact * i
    i += 1
print("Factorial number:",fact)'''


# Interview program

'''i = 1
while(i):
    print(i)
    i += 1
    print("Welcome")'''
    
'''i = 1
while(i):
    print(i)
    print("Welcome")'''
    
# Different between break & continue statement?
'''print("Use of break Statement:-")
i = 1
while(i<=10):
    if(i==5):
        break
    else:
        print(i)
    i += 1
    
print("Use of continue statement:-")
i = 1
while(i<=10):
    i += 1
    if(i==5):
        continue
    else:
        print(i)'''
        
'''print("Use of continue statement:-")
i = 1
while(i<=30):
    i += 1
    if(i%2==0):
        continue
    else:
        print(i, end=' ')'''
        

# Different between break and exit() function:

'''print("Use of exit() statement:-")
i = 0
while(i<=9):
    i += 1
    if(i==5):
        exit()
    else:
        print(i, end=' ')'''
        
# infinite loop

'''i = 1
while(i):
    print(i)
    i += 1
    '''
    
'''i = 1
while(True):
    print(i)
    i += 1'''
    
# check Even number 1 to 100 using while loop? without conditional statement?

'''i = 1
while(i<=100):
    print(i,end=' ')
    i += 2'''
    
# check Odd number 1 to 100 using while loop? without conditional statement?
'''
i = 2
while(i<=100):
    print(i,end=' ')
    i += 2'''
    
# Print the table 1 to 10 using while loop? in the formate 2*1=2
'''while(True):
    n = int(input("Enter the number:"))
    i = 1
    while(i<=10):
        print(n,'*',i,'=',n*i)
        i += 1
    ch = input("Do u continue(y/n)")
    if(ch=='Y',ch=='y'):
        continue
    else:
        exit()'''
        
# Enter any number at the run time is factoreal number? in this formate 4*3*2*1=24

'''n = int(input("Enter the any number:"))
fact = 1
i = n
while(i>=1):
    fact = fact * i
    if(i==1):
        print(i,end='=')
    else:
        print(i,end='*')
    i -= 1
print(fact)'''

# How to create dynamic list using while loop?
# int
'''n = int(input("Enter any number:"))
i = 0
list = []
while(i<=n):
    x = int(input("Enter any number:"))
    list.append(x)
    i+=1
print(list)
'''
# float

'''n = int(input("Enter any number:"))
i = 1
list = []
while(i<=n):
    x = float(input("Enter any number:"))
    list.append(x)
    i+=1
print(list)'''

# strig

'''n = int(input("Enter any number:"))
i = 1
list = []
while(i<=n):
    x = input("Enter any number:")
    list.append(x)
    i+=1
print(list)
'''

# dictionary

'''n = int(input("Enter any number:"))
i = 1
dic = {}
while(i<=n):
    x = int(input("Enter any items:"))
    dic[i]=x
    i+=1
print(dic)'''
