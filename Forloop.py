# F-string
  
'''d = 17
m = "August"
y = 2026.00
print("Today is {0} {1} {2}".format(d,m,y))
print(f"Today is {d} {m} {y}")'''

# for loop

'''color = ['red','blue','black','green']
for i in color:
    print(i)'''

# tuple

'''for i in (1,2,3,4,5,6,7,8,9,10):
    print(i,end=' ')'''

# String

'''for i in "Welcome":
    print(i)
'''

# Dictionary

dic = {'id':11,"name":'raj,','age':21,'profiles':'manager','salary':55265}
'''for i in dic:
    print(dic)'''

'''for i,j in dic.items():
    print((dic))
'''

'''for i,j in dic.items():
    print(i,"=>" ,j)'''

# Set

'''for a in {1,2,1,2,3,4,2,3,1,2,4}:
    print(a)'''

# Range

'''for i in range(10):
    print(i,end=' ')'''

'''for i in range(1,11):
    print(i,end=' ')'''

# display the even number 1 to 100

'''for i in range(2,100,2):
    print(i,end=' ')'''

# display the odd number 1 to 100

'''for i in range(1,100,2):
    print(i,end=' ')'''

# indexing with loop

'''color = ['red','green','yellow','blue']
for i in range(len(color)):
    print(i,color[i])'''

# Enumerate():- Is a function in python it is use to list formate

'''color = ['red','green','blue','black']
for i , j in enumerate(color):
    print(i,j)'''

# Use of zip() function using for loop

'''id = [11,22,33,44]
name =['raja','sonu','raj','kamlesh']
age = [21,23,35,22]
salary =[35000,45000,55000,65000]
city =['noida','delhi','rajshthan','mumbae']
for i in zip(id,name,age,salary,city):
    print(i)'''

# iteractor

color = ['red','black','blue','green','yellow']
for i in color:
    print(i)