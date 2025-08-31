# q1 wap for to create a class programmer for restroing information of few programmers


# class programmer:
#     company= "microsoft"
#     def __init__(self , name, salary, pin):
#         self.name=name
#         self.salary=salary
#         self.pin=pin
# p= programmer("shravan", 120000, 845305)
# s= programmer("sk", 12000, 84505)
# t= programmer("sss", 120000, 845305)
# print(p.name, p.salary, p.pin , p.company)
# print(s.name, s.salary, s.pin ,s.company)
# print(t.name, t.salary,t.pin , t.company)



# q2 write a class for calculator  capable of finding square , cube and square rot of a number

# class calculator:
#     def __init__(self, n):

#         self.n= n
#     def square(self):
#         print(f"the square is {self.n*self.n}")
#     def cube(self):
#         print(f"the cube  is {self.n*self.n*self.n}")
#     def squareroot(self):
#         print(f"the squareroot is {self.n**1/2}")
#         # ** se power indicate hota hai
# a = calculator(n)
# a.cube()
# a.square()
# a.squareroot()


# q3

# class demo:
#     a=4
# o = demo()
# print(o.a)#print the class attributes because the instance attributes is not present
# o.a =0 # instance attribute is set
# print(o.a) #prints the instance attributes because instance attributes is present
# print(demo.a)


# q4 static method to to greet user with hello



# class calculator:
#     def __init__(self, n):
#         self.n= n
#     def square(self):
#         print(f"the square is {self.n*self.n}")
#     def cube(self):
#         print(f"the cube  is {self.n*self.n*self.n}")
#     def squareroot(self):
#         print(f"the squareroot is {self.n**1/2}")
#         # ** se power indicate hota hai
# @staticmethod 
# def hello():

#    print("hello world")
# a = calculator(n)
# a.cube()
# a.square()
# a.squareroot()
# a.hello()


# q5  book tocket , running status , and get fare inforation

# from random import randint
# class train:
#     def __init__(self, trainno):
#         self.trainno = trainno
    
#     def book(self , fro , to):
#         print(f"ticket is booked in trainno:{self.trainno} from {fro} to {to}")
#     def getstatus(self):
#         print(f"trian no{self.trainno} is running on tie")
#     def getfare(self , fro , to ):
#         print(f"ticket fare in trainno:{self.trainno} from{fro} to {to} is {randint(222 , 5555)}")
# t= train(12399)
# t.book( "rampur" , "delhi")
# t.getstatus()
# t.book("rampur" , "delhi")


# q6


# from random import randint
# class train:
#     def __init__(slf, trainno):
#         slf.trainno = trainno
    
#     def book(self , fro , to):
#         print(f"ticket is booked in trainno:{self.trainno} from {fro} to {to}")
#     def getstatus(self):
#         print(f"trian no{self.trainno} is running on tie")
#     def getfare(self , fro , to ):
#         print(f"ticket fare in trainno:{self.trainno} from{fro} to {to} is {randint(222 , 5555)}")
# t= train(12399)
# t.book( "rampur" , "delhi")
# t.getstatus()
# t.book("rampur" , "delhi")