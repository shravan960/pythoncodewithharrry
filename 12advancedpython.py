# 1)WALRUS OPERATOR


#using walrus operator
# if(n := len([1,2,3,4,5]))>3 :
#     print(f"list id too long ({n} element , expected <= 3)")# output : list is too long (5 element, expected <=3)


#2)TYPE DEFINATION 

# from typing import list, union, Tuple
# n: int=5
# name: str= "harry"
# def sum(a: int, b: int) -> int:
#     return a+b

#3) MATCH CASE
# def http_status(status):
#     match status:
#         case 200:
#             return "ok"
#         case 404:
#             return "not found"
#         case 500:
#             "internal server error"
#         case _:
#             "unknown status" 
# print(http_status(200))


#4) EXCEPTIONHANDLING IN ADVANCED PYTHON 

# try:
#   a= int(input("hey enter a number: "))
#   print(a)
# except Exception as e:
#   print(e)
# print("thank you")


# try:
#   a= int(input("hey enter a number: "))
#   print(a)
# except ValueError as v:
#   print("hey")
#   print(v)
  
# except Exception as e:
#   print(e)
# print("thank you")


#5)RAISING EXCEPTION
# a= int(input("enter a number:"))
# b= int(input("enter second number: "))
# if(b==0):
#     raise ZeroDivisionError("your programm is not meant to divide number by zero")
# else:

#    print(f"the division a/b is {a/b}")



#6) TRY WITH ELSE
# try:
#     a=int(input("hey, enter a number: "))
#     print(a)
# except Exception as e:
#     print(e)
# else:
#     print("i am inside else")


#6.2 TRY WITH FINALLY

# try:
#     a=int(input("hey, enter a number: "))
#     print(a)
# except Exception as e:
#     print(e)
# finally:
#     print("i am inside else")


# def main():
#     try:
#         a=int(input("hey, enter a number: "))
#         print(a)
#     except Exception as e:
#         print(e)
#         return
#     finally:
#         print("i am inside finally")
# main()


#7 NAME==MAIN
# def myfunc():
#     print("hello world")
# myfunc()
# print(__name__)

#9GLOBAL 

# a=89
# def fun():
#     a=89
#     print(a)
# print(a)
# fun()
# print(a)


# 10 ENUMERATION
# l=[2,3,6,7,897]
# index =0
# for item in l:

#   index += 1
#   print(f"the item number {index} is { item}")



# this can be simplified using enumerate functions

# l=[2,3,6,7,897]
# for index, item in enumerate(l):
#     print(f"the item number at index {index} is {item}")
 

# 11 LIST COMPREHENSION
# mylist=[1,2,3,4,5,6,8,9]
# squarelist=[]
# for item in mylist:
#     squarelist.append(item*item)
# print(squarelist)


mylist=[1,2,3,4,5,6,8,9]
squarelist=[i*i for i in mylist]
   
print(squarelist)




