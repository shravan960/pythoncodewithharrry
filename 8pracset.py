# Q1 GREATEST AMONG THREE NUMBR USING FUNCTION

# def greatest(a,b,c):
#     if(a>b and a>c):
#         return a
#     elif(b>a and b>c):
#         return b
#     elif(c>a and c>b):
#         return c
# a=3
# b=5
# c=1
# print(greatest(a,b,c))





# Q2 FUNCTION TO CONVERT CELCIOUS TO FERANITE

# def f_to_c(f):
#   return 5*(f-32)/9
# f=int(input("enter temp in f: "))
# print(f"{f_to_c(f)}")




# Q3
# print("a")
# print("b")
# print("c", end="") #end skip the new line
# print("d", end="")
 




# Q4
# def sum(n):
#     if(n==1):
#         return 1
#     return sum(n-1) +n
# print(sum(4)) 




# q5
# def pattern(n):
#     if(n==0):
#         return
#     print("*"*n)
#     pattern(n-1)
# pattern(3)



# q6
# def inch_to_cm(inch):
#     return inch*2.54
# n=int(input("enter value in inches: "))
# print(f" the corresponding value in cm is {inch_to_cm(n)}")




# q7
# def rem(l , word):
#     for item in l:
#         l.remove(word)
#         return l
# l=["shravan", "rohan" , " shubham", "an"]
# print(rem(l, "an"))


# def rem(l , word):
#     n=[]
#     for item in l:
#         if not(item==word):
#             n.append(item.strip(word))
#     return n
       
# l=["shravan", "rohan" , " shubham", "an"]
# print(rem(l, "an"))




# q8 multiply of number using function

# def multiply(n):
#     for i in range(1, 11):
#         print(f"{n}x{i}={n*i}")
# multiply(4)