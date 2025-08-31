'''
a= "a very long sting with email
email=[]
3 sec
'''

# f=open("file.txt")
# data=f.read()
# print(data)
# f.close()


# f=open("file.txt")
# # lines=f.readlines()
# # print(lines, type(lines))


# line1=f.readline()
# print(line1, type(line1))
# line2=f.readline()
# print(line2, type(line2))
# line3=f.readline()
# print(line3, type(line3))
# f.close()


# f=open("file.txt")
# line=f.readline() 
# while(line != ""):
#      print(line)
#      line=f.readline()
# f.close()




f=open("file.txt")
print(f.read())
f.close()

#the same can be written using with statement like this:
with open("file.txt") as f:
    print(f.read())
#you dont have to explictly close the file
