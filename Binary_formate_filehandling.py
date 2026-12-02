# How to Handle binary file

#pahale ham ak library import karenge
# import pickle

# esme two method hota hai
# pickle.load():- This method are used for to read binary file

# pickle.dump():- This method are used for to write binary file data

# Write binary data using using module:-

'''import pickle
courselist = ['JAVA','PHP','PYTHON','JAVASCRIPT','C','C++']
outfile = open("sample.dat","wb")
pickle.dump(courselist,outfile)
outfile.close()'''


# Read binary data using pickle modyles

'''import pickle
infile = open("sample.dat","rb")
newlist = pickle.load(infile)
print(newlist)
infile.close()'''


'''import pickle

def storedata():
     employee = {1:{'name':'Aman','age':22,'gender':'male'},
                 2:{'name':'Rakesh','age': 21,'gender':'male'},
                 3:{'name':'Kajal','age':24,'gender':'female'}}
     
     obj = open('sample.dat','wb')
     pickle .dump(employee,obj)
     obj.close()

def loaddata ():
     obj = open('sample.dat','rb')
     data = pickle.load(obj)
     for keys in data:
         print(keys,'=>',data[keys])
         obj.close()
storedata()
loaddata()'''