# to calclate average of 50 is so lenhy time consuming takes a lot of ,line so thats why use function


# syntax of function looks like
# def func1():
#     print("hello")

# funcc1()=function call


# def avg(): #function defination all till print 
#     a=int(input("enter your number: "))
#     b=int(input("enter your number: "))
#     c=int(input("enter your number: "))
#     average=(a+b+c)/3
#     print(average)
# avg() #function call
# avg()
# avg()
# avg()
# avg()

# def goodday():
#     print("good day") 
# goodday()


# two types of function 1. user define function, 2. inbuilt function(len(), print())

# FUNCTION WITH ARGUMENT

# def goodday(name):
#     print("good day," + name)
# goodday("shravan")
# goodday("sk")
# goodday("srm")

# def goodday(name, ending):
#     print("good day," + name)
#     print(ending)
# goodday("shravan", "thankyou")
# goodday("sk","thankyou" )
# goodday("srm" , "thankyou")


# FUNCTION WITH RETURN VALUE
# def goodday(name, ending):
#     print("good day," + name)
#     print(ending)
#     return
# a=goodday("shravan", "thankyou")
# print(a)


# def avg(): 
#     a=int(input("enter your number: "))
#     b=int(input("enter your number: "))
#     c=int(input("enter your number: "))
#     average=(a+b+c)/3
#     print(average)
#     return
# a=avg() 



# DEFAULT ARGUMENT
# def goodday(name, ending="thank you"):
#     print(f"good day , {name}")
#     print(ending)
# goodday("harry")
# goodday("rohan", "thanks")
 



#  '''
# factorial(0)=1
# factorial(1)=1
# factorial(3)=3*2*1
# ''' 

# def factorial(n):
#     if(n==0 or n==1):
#         return 1
#     return n* factorial(n-1)
# n=int(input("enter a number: "))
# print(f"the factorial of number is: {factorial(n)}")