'''num = {10,20,30,40}
print(num)
print(type(num))'''

'''num = {10,20,10,30,20,40,30,40}
print(num)
num.add(50)
print(num)
num.remove(20)
print(num)'''

'''number1 = int(input("Enter the number:"))
number2= int(input("Enter the number:"))
number3= int(input("Enter the number:"))
number4= int(input("Enter the number:"))
num={number1,number2,number3,number4}
print(num)
'''

#  .Union |  : dono sets ko combine karata hai

'''a = {1,2,3,4}
b = {3,4,5,6}
print(a|b)
print(a.union(b))'''


# . Intersection &  dono me jo comman hoga vahi deta hai

'''a = {1,2,3,4}
b = {3,4,5,6}
print(a&b)
print(a.intersection(b))'''


# differene - : Pahle set me jo hai lekin second set me nahi ho

'''a = {1,2,3,4}
b = {3,4,5,6}
print(a-b)
print(b-a)
'''

# Symmetric Difference ^  :  Jo elements ak set me ho common wale me nahi

'''a = {1,2,3,4}
b = {3,4,5,6}
print(a^b)
print(a.symmetric_difference(b))'''


# One program check the all condition

'''a = {1,2,3,4}
b = {3,4,5,6}
print(a|b)  # {1,2,3,4,5,6}
print(a&b)  # {3,4}
print(a-b)  # {1,2,}
print(b-a)  # {5,6}
print(a^b)  # {1,2,5,6}'''

'''a = {10,20,30,40}
b = {30,40,50,60}
print(a|b)  # {10,20,30,40,50,60}
print(a&b)  # {30,40}
print(a-b)  # {10,20}
print(b-a)  # {50,60}
print(a^b)  # {10,20,50,60}'''

# .discard() : discard() and remove() dono same kam karte hai lekin dono me ak difference hai .
# Ham yesa koi number dete jo set me nahi hota hai to voha discard error nahi deta hai jabki remove error deta hai
#  discard(50) = to yeha error nahi aayega , remove(50)=denge to error aayega. 

'''a = {10,20,30,40}
a.discard(20)
print(a)
a.discard(50)
print(a)
a.remove(50)
print(a)'''

# .pop() :  Set me pop koi bhi element delete kar sakta hai kyuki ye unordered hota hai.

'''a = {10,20,30,40,50}
x= a.pop()
print(x)
print(a)'''

# .update()  : Update ka use kar ke multiple value add kar sakte hai

'''a = {10,20,30,40,50,60}
a.update((50,60,70,80,90,100))
print(a)'''

# clear()  :

'''a = {10,20,30,40,50}
a.clear()
print(a)
'''
