# class employee:
#     company= "itc"
#     def show(self):
#         print(f"the name of the employee is {self.name} and the sallary is {self.salary}")
# class programmer:
#     company="itc infotech"
#     def show(self):
#         print(f"the name is {self.name} and the salary is {self.salary}")
#     def showlanguage(self):
#         print(f"the name is {self.name} and he is good with{self.language} language")
# a= employee()
# b= programmer()
# print(a.company, b.company)




# class employee:
#     company= "itc"
#     def show(self):
#         print(f"the name of the employee is {self.name} and the sallary is {self.salary}")
# class programmer(employee):
#       company= "itc infotech"
#       def showlanguage(self):
#         print(f"the name is {self.name} and he is good with{self.language} language")
# a= employee()
# b= programmer()
# print(a.company, b.company)

# MULTIPLE INHERITANCE

# class employee:
#     company="itc"
#     name="default name"
#     def show(self):
#         print(f"the name of the employee is {self.name} and the salary is {self.company}")
# class coder:
#     language="python"
#     def printlanguage(self):
#         print(f"ou of all the language here is your language: {self.language}")
# class programmer(employee, coder):
#     comapny="itc infotech"
#     def showlanguage(self):
#         print(f"the name is {self.company} and he is good with {self.language}")
# a=employee()
# b=programmer()
# b.show()
# b.printlanguage()
# b.showlanguage()



# MULTILEVEL INHERITANCE
# class employee:
#     a=1
# class programmer(employee):
#     b=2
# class manager(programmer):
#     c=3
# o = employee()
# print(o.a)
# o=programmer()
# print(o.a, o.b)
# o=manager()
# print(o.a, o.b, o.c)


# SUPER 

# class employee:
#     def __init__(self):
#         print("constructor of employee")
#     a=1
# class programmer(employee):
#     def __init__(employee):
#         print("constructor of programmer")
#     b=2
# class manager(programmer):
#     def __init__(programmer):
#         super() .__init__()
#         print("constructor of manager")
#     c=3
# # o=employee()
# # print(o.a)
# # o=programmer()
# # print(o.a, o.b)
# o=manager()
# print(o.a, o.b, o.c)
# #super method is used acess the method of a super class int the derived class


#CLASS METHOD 


# class employee:
#     a=1
#     @classmethod #class method use hota hai class ka sttribute dikhane ke liye naki instance ka . aur isme self ke jagah cls ka use karte hai
#     def show(cls):
#         print(f"the class value of a is {cls.a}")
# e=employee()
# e.a=45
# e.show()


# PROPERTY DECORATOR


# class employee:
#     a=1
#     @classmethod  
#     def show(cls):
#         print(f"the class value of a is {cls.a}")
#     @property
#     def name(self):
#         return self.ename
#     @name.setter
#     def name(self, value):
#         self.ename=value
# e=employee()
# e.a=45
# e.name="shravan kumar"
# print(e.name)
# e.show()



# class employee:
#     a=1
#     @classmethod  
#     def show(cls):
#         print(f"the class sttribute of a is {cls.a}")
#     @property
#     def name(self):
#         return f"{self.ename} {self.lname}"
#     @name.setter
#     def name (self, value):
#         self.fname=value.split(" ")[0]
#         self.lname=value.split(" ")[1]
# e=employee()
# e.a=45
# e.name="shravan kumar"
# print(e.fname , e.lname)
# e.show()


# OPERATOR OVERLOADING

class number:
    def __init__(self, n):
        self.n=n
    def __add__(self, num):
        return self.n + num.n
n = number(1)
m=number(2)
print(n+m)



