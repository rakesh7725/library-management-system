# Rendom to Access of file
# .load()
# .dumo(effect,from_what)
obj = open("sample.txt","w")
obj.write("Welcome to file handling ")
obj.close()

obj = open("sample.txt","r")
pos = obj.tell()
print("Position=",pos)
print(obj.read(8))

pos = obj.tell()
print("Position=",pos)
print(obj.read(8))

pos = obj.tell()
print("Position=",pos)
print(obj.read(8))

pos = obj.tell()
print("Position=",pos)
obj.seek(+3,0)

pos = obj.tell()
print("Position=",pos)
print(obj.read(4))