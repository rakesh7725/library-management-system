'''n = int(input("Enter the number:"))
i = 1
while(i<=10):
    print(n * i,end=' ')
    i += 1'''
    
    
 # print Table
    
'''while(True):
    n = int(input("Enter the number:"))
    i = 1
    while(i<=10):
        print(n*i,end=' ')
        i += 1
    ch = input("Do you continue(y/n):")
    if(ch=='Y' or ch=='y'):
        continue
    else:
        exit()'''
        
# (1). Display all even number b/w 1 to 100 in horizentally using while loop? without
#      using any condition statement?

'''i = 1
while(i<=100):
    print(i,end=' ')
    i += 2'''
    
# (2). Display all odd number b/w 1 to 100 in horizentally using while loop? without
#      using any condition statement?

'''i = 2
while(i<=100):
    print(i,end=' ')
    i += 2'''
    
# (3). Enter any number at ru time and display of this 1 to 10 using while loop? 
# without using any condition statement?

'''while(True):
    n = int(input("Enter the any number:"))
    i = 1
    while(i<=10):
     print(n,'*',i,'=',n*i)
     i += 1
    ch = input("Do u continue(y/n)")
    if(ch=='Y' or ch=='y'):
     continue
    else:
        exit()'''
        

# (4). Enter any number at run time display factorial of this number? while loop? 
# in this farmat? 4*3*2*1=24

'''n = int(input("Enter the number:"))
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

#(5). Enter any number at a run time check this number is a Prime number or not prime number
#     Using while loop?
 
'''n = int(input("Enter the number:-"))
i = 2
count = 0
while(n % i == 0):
    count = 1
    break
    i += 1
if(count == 0 and n>1):
    print("Is a prime number")
else:
    print("Is not prime number")'''
    

#(6). Enter any number at run time and display fibonacci series using while loop? in the format 
#     1 1 2 3 5 8 13 21 34

'''n = int(input("Enter the number:"))
a = 0
b = 1
i = 1
while(i<=n):
    print(a,end=' ')
    c = a + b
    a = b
    b = c
    i += 1'''
    
# (7). Enter any number 10 number at the run timedisplay total of all there number and average?
#      Using while loop?
'''i = 1
total = 0
while(i<=10):
    n = int(input("Enter the number: "))
    total = total + n
    i += 1
avrage = total / 10
print("Total=",total)
print("Average=",avrage)'''
    
# (8). Enter any number 10 number run time display even number? and total of all Even number?

'''i = 1
total = 0
while(i<=10):
    n = int(input("Enter the number:"))
    if(i%2==0):
        print("Even number",n)
        total = total + n
    i += 1
print("Total all of the even number:",total) '''


# 
    