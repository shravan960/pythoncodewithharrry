# q1

# a1=int(input("enter num ber 1:"))
# a2=int(input("enter num ber 2:"))
# a3=int(input("enter num ber 3:"))
# a4=int(input("enter num ber 4:"))
# if(a1>a2 and a1>a3 and a1>a4):
#     print("greater number is a1: ", a1)
 
# elif(a2>a1 and a2>a3 and a2>a4):
#     print("greater number is a2: ", a2)
 
# elif(a3>a2 and a3>a1 and a3>a4):
#     print("greater number is a3: ", a3)
 
# elif(a4>a2 and a4>a3 and a4>a1):
#     print("greater number is a4: ", a4)
 

# q2

# marks1=int(input("enter marks 1: "))
# marks2=int(input("enter marks 2: "))
# marks3=int(input("enter marks 3: "))
# total_percentage =((100)*( marks1+ marks2 + marks3))/300
# if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
#     print("you are pass")
# else:
#     print("you are failed") 

# q3

# p1="make a lot of money"
# p2="buy now"
# p3="subscribe this"
# p4="click this"
# message=input("enter your comment: ")
# if((p1 in message) or (p2 in message) or (p3 in message)):
#     print("this is not a spam")
# else:
#     print("not a spam")

# q4
# username=input("enter username")
# if(len(username)<10):
#     print("user name contain less than 10 chracter :")
# else:
#     print("all is well!")

# q5

# l=["shravan", "rohan", "divya", "shubham"] 
# name=input("enter your name:")
# if(name in l):
#     print( "your name is in list")
# else:
#     print("your name is not in list")

# q6
# marks=int(input("enter your grade: "))
# if(marks<=100 and marks>=90):
#     grade="ex"
# if(marks<90 and marks>=80):
#     grade="a"
# if(marks<80 and marks>=70):
#     grade="b"
# if(marks<70 and marks>=60):
#     grade="c"
# if(marks<60 and marks>=50):
#     grade="d"
# if(marks<50 ):
#     grade="f"
# print("your grade is :",grade)

# q7
post=input("enter your post: ")
if("harry".lower() in post.lower()):
    print("this post is talking about harry")
else:
    print("this post is not talking about harry")