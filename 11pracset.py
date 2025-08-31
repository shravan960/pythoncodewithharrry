# class twodvector:
#     def __init__(self, i,j):
#         self.i=i
#         self.j=j
#     def show(self):
#         print(f"the vector is: {self.i}i + {self.j}j")
# class threedvector(twodvector):

#     def __init__(self, i,j,k):
#          super().__init__(i,j)
#          self.k=k
        
#     def show(self):
#         print(f"the vector is: {self.i}i + {self.j}j + {self.k}k")
# a=twodvector(1,2) 
# a.show()
# b = threedvector(1,7,3)
# b.show()





# q2  
# class Animals:
#     pass  
# class pets(Animals):
#     pass
# class dog(pets):
#     @staticmethod
#     def bark():
#         print("bow bow!")
# d=dog()
# d.bark()





# q3 class employee and salary and increament property to  it 

# class employee:
#     salary=1234
#     increament=20
#     @property
#     def salaryafterincreament(self):
#         return (self.salary + self.salary*(self.increament/100))
#     @salaryafterincreament.setter
#     def salaryafterincreament(self, salary):
#         self.inreament=((salary/self.salary) -1)*100
# e=employee() 
# # print(e.salaryafterincreament)
# e.salaryafterincreament=280.8
# print(e.increament)




# q4 complex number addtion and multiplication


# class comlex:
#     def __init__(self, r,i):
#         self.r=r
#         self.i=i
#     def __add__(self, c2):
#         return complex(self.r + c2.r , self.i + c2.i)
#     def __str__(self):
#         return f"{self.r} + {self.i}i"
# c1=complex(1,2)
# c2=complex(3,4)
# print(c1 + c2)



# q5

# class vector:
#     def __init__(self, x,y,z):
#         self.x=x
#         self.y=y
#         self.z=z
#     def __add__(self, other):
#         result= vector(self.x + other.x, self.y + other.y, self.z +  other.z)
#         return result
#     def __mul__(self, other):
#         result= self.x*other.x + self.y*other.y + self.z*other.z
#         return result
#     def __str__(self):
#         return f"vector{self.x},{self.y},{self.z}"
# #test the implementation
# v1=vector(1,2,3)
# v2=vector(4,5,6)
# v3= vector(7,8,9) #same dimension vector

# print(v1+v2) #op vector (5,7,9)
# print(v1*v2) #op(32)

# print(v1+v3) #op-8,10,12
# print(v1*v3) #50


# q6

# class vector:
#     def __init__(self, x,y,z):
#         self.x=x
#         self.y=y
#         self.z=z
#     def __add__(self, other):
#         result= vector(self.x + other.x, self.y + other.y, self.z +  other.z)
#         return result
#     def __mul__(self, other):
#         result= self.x*other.x + self.y*other.y + self.z*other.z
#         return result
#     def __str__(self):
#         return f"{self.x}i,{self.y}j,{self.z}k"
# #test the implementation
# v1=vector(1,2,3)
# v2=vector(4,5,6)
# v3= vector(7,8,9) 

# print(v1+v2) 
# print(v1*v2) 

# print(v1+v3) 
# print(v1*v3) 


# q6


class vector:
    def __init__(self,l):
        self.l=l
        def __len__(self):
            return len(self.l)
        v1= vector([1,2,3])
        print(len(v1))
        
    






        
        