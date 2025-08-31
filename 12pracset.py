# q1

# try:
#     with open("1.txt", "r") as f:
#         print(f.read())
# except Exception as e:
#     print(e)
# try:
#     with open("1.txt", "r") as f:
#         print(f.read())
# except Exception as e:
#     print(e)
# try:
#     with open("1.txt", "r") as f:
#         print(f.read())

# except Exception as e:
#     print(e)        
# print("thank you")



# q2 wap to print 3,5,7 from a list using enumerate fn

# l=[1,2,3,4,5,6,7,8]
# for i , item in enumerate(l):
#     if i==2 or i==4 or i==6:
#         print(item)


# q3 list comprehension to print multiplication table

# n=int(input("enter a number: "))
# table =[n*i for i in range(1,11)]
# print(table)



# q4 zero division error 

# try:
#     a=int(input("enter a: "))
#     b=int(input("enter b: "))
#     print(a/b)
# except ZeroDivisionError as v:
#     print("infinite")
 
# q5 multiplication table 
n=int(input("enter a number: "))
table =[n*i for i in range(1,11)]
with open("tables.txt", "a") as f:
    f.write(str(table) +  "\n")