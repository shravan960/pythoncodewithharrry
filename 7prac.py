# q1 table of any number
# n=int(input("enter a numer: "))
# for i in range(1,11):#n-1 tak leta hai range me isliye 11 
#     print(f"{n}x{i}={n*i}")





# q3 table using while loop
# n=int(input("enter the number: "))
# i=1
# while(i<11):
#     print(f"{n}x{i}={n*i}")
#     i+=1




# q2
# l=["harry", "sohan", "sachin", "shravan", "rahul"]
# for name in l:
#     if(name.startswith("s")):
#         print(f"hello {name}")




# # q4 check the number is prime or not
# n=int(input("enter the number:"))
# for i in range(2,n):
#     if(n%i)==0:
#         print("number is not prime:")
#         break
# else:
#     print("number is prime")





 
# # q5 sum of natural number
# n=int(input("enter the number:"))
# i=1
# sum=0
# while(i<n):
#     sum +=i
#     i+=1
# print(sum)




# q6 FACTORIAL OF A  GIVEN NUMBER

# n=int(input("enter the number:"))
# product =1
# for i in range(1,n+1):
#     product=product*i
# print(f"the factorial {n} is {product}")



# q7 star printing 


# '''
# for n=5 
#      *  
#     ***
#    *****
#   *******
#  *********
# '''
# n=int(input("enter the number: ")) 
# for i in range(1, n+1):
#     print(" "*(n-i), end=" ")
#     print("*"* (2*i-1), end=" ")
#     print(" ")


# q8 pattern printing
# '''
# *  
# **
# ***
# ****
# '''
# n=int(input("enter the number: ")) 
# for i in range(1, n+1):
    
#     print("*"*i, end=" ")
#     print(" ")

# q9
# n=int(input("enter the number: ")) 
# for i in range(1, n+1):
#     if(i==1 or i==n):
#         print("*"*n, end="")
#     else:
#         print("*", end="")
#         print(""*(n-2), end=" ")
#         print("*", end="")
#     print(" ")


# q10 multiplication of number in reverse order

n= int(input("enter the number: "))
for i in range(1,11):
    print(f"{n}x{11-i}={n*(11-i)}")