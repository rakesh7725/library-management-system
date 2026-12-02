# Display the same disign
'''*
**
***
****
*****'''

'''for i in range(1,6):
    for j in range(1,i+1):
        print("*",end='')
    print()'''

#(2)

'''1
22
333
4444
55555'''

'''for i in range(1,6):
    for j in range(1,i+1):
        print(i,end='')
    print()'''

#(3)
'''1
12
123
1234
12345'''

'''for i in range(1,6):
    for j in range(1,i+1):
        print(j,end='')
    print()'''

#(4)
'''*****
*****
*****
*****
*****'''

'''for i in range(1,6):
    for j in range(1,6):
        print("*",end='')
    print()'''

#(5)
'''11111
22222
33333
44444
55555'''

'''for i in range(1,6):
    for j in range(1,6):
        print(i,end='')
    print()'''

#(6)
12345
12345
12345
12345
12345
'''
for i in range(1,6):
    for j in range(1,6):
        print(j,end='')
    print()'''

# (7)
'''*****
****
***
**
*'''

'''for i in range(1,6):
    for j in range(5,i-1,-1):
        print("*",end='')
    print()
'''

# Floyd's triangle (8)
'''1
2 3
4 5 6
7 8 9 10
11 12 13 14 15'''

'''k = 1
for i in range(1,6):
    for j in range(1,i+1):
        print(k,end=' ')
        k+=1
    print()'''

#(9)
'''A
A B
A B C
A B C D
A B C D E'''

'''for i in range(65,70):
    for j in range(65,i+1):
        print(chr(j),end='')
    print()'''

#(10)
'''A
B B 
C C C 
D D D D 
E E E E E'''

'''for i in range(65,70):
    for j in range(65,i+1):
        print(chr(i),end='')
    print()'''

#(11)
'''R 
R A 
R A K 
R A K E 
R A K E S 
R A K E S H '''

'''str1 = "RAKESH"
for i in range(0,6):
    for j in range(0,i+1):
        print(str1[j],end='')
    print()'''

#(12) 
'''str1 = "PYTHON"
for i in range(0,6):
    for j in range(0,i+1):
        print(str1[j],end='')
    print()'''

#(13).

'''for i in range(0,5):
    for j in range(0,5-i-1):
        print(end=' ')
    for j in range(0,i+1):
        print("*",end=' ')
    print()'''

#(14)

'''for i in range(0,5):
    for j in range(0,i+1):
        print(end=' ')
    for j in range(0,5-i-1):
        print("*",end=' ')
    print()'''

#(15).

'''for i in range(0,5):
    for j in range(0,5-i-1):
        print(end=" ")
    for j in range(0,i+1):
        print("*",end='')
    print()'''

# The display piramint give input users number

'''num=int(input("Enter any number:"))
for i in range(0,num):
    for j in range(0,num-i-1):
        print(end=' ')
    for j in range(0,i+1):
        print("*",end=" ")
    print()'''

# Reverse order

'''num=int(input("Enter any number:"))
for i in range(0,num):
    for j in range(0,i+1):
        print(end=' ')
    for j in range(0,num-i-1):
        print("*",end=" ")
    print()'''
