# class employee:
#     #name="harry"
#     language = "py" #this is an class attributes
#     salary=120000

# harry = employee()
# harry.name="shravan"  #this is a class atrributes
# print(harry.language, harry.salary)
# rohan=employee() 
# rohan.name="roshani"
# print(rohan.language, rohan.name, rohan.salary)

# # here name is object attributes andd salary are class attributes as they directly belongs to the class

# #noun->class->employee
# # adjective->attributes, name, age
# # verbs->methods->getsalary(),increament()

#2 INSTANCE VS CLASS 
# instance>class
# 
#  
# class employee:
#     language="pyhton"

#     salary=10000
# harry=employee()
# # harry.language="js"
# print(harry.language, harry.salary)


# class employee:
#     language="pyhton"
#     salary=10000
#     def getinfo(self):
#         print(f"the language is {self.language}. the salary is {self.salary}")
#     # @staticmethod
#     def greet(self):
#         print("good morning")
# harry=employee()
# harry.language="js"
# harry.getinfo()
# harry.greet()
# # employee.getinfo()


# CONSTRUCTOR


# class employee:
#     language="pyhton"
#     salary=10000
#     def __init__(self): #dunder method which is automatically called
#         print("i am creating ann object")
#     def getinfo(self):
#         print(f"the language is {self.language}. the salary is {self.salary}")
#     def greet(self):
#         print("good morning")
# harry=employee()
# harry.name="shravan"
# print(harry.name, harry.salary)



# class employee:
#     language="pyhton"
#     salary=10000
#     def __init__(self, name, salary, language):
#         self.language=language
#         self.salary=salary
#         self.name=name 
#         print("i am creating ann object")
#     def getinfo(self):
#         print(f"the language is {self.language}. the salary is {self.salary}")
#     def greet(self):
#         print("good morning")
# harry=employee("shravan", 12000, "python" )
# harry.name="shravan"
# print(harry.name, harry.salary , harry.language)








      
