#file= open('newfile.pdf', 'w')
#file.write("hello world! This is amazing\n")

#reading a file
#file=open('newfile.pdf', 'r')
#data=file.read()
#print(data)

#appending content to a file
#file.write("so we r crashing at a pool party") 

#reading a line
#file=open('newfile.pdf', 'r')
#data=file.readlines()
#print(data)

#Error handling with try-except
#try:
    #file = open('randomfile.pdf', 'r')
    #content=file.read()
   # print(content)
#except FileNotFoundError:
   # print("File Not Found")


#creating a file 
file= open('filehandling.pdf', 'w')
file.write("Attending week4 assignment")

#reading a file
file=open('filehandling.pdf', 'r')
data=file.read()
print(data)

#Error handling with try-except
try:
     file = open('filehandling.txt', 'r')
     content=file.read()
     print(content)
except FileNotFoundError:
     print("File Not Found")