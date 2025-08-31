# q1

# f=open("poem.txt")
# content=f.read()
# if("twinkle" in content):
#     print("the word twinkle is present in the content")
# else:
#     print("the word twinkle is not present in the content")
# f.close()

 
#q2


# import random
# def game():
#     print("you are playing the game")
#     score=random.randint(1,62)
#     #fetch the high score
#     with open("highscore.txt") as f:

#         highscore=f.read()
    
#         if(highscore !=""):
#             highscore=int(highscore)
#         else:
#             highscore=0
#     print(f"your score: {score}")
#     if(score>highscore or highscore==""):
#         with open("highscore.txt", "w") as f:
#             f.write(str(score))
#         #write this high score to the file
#         return score
# game()


# q3 table of 2 to 20


# def generateTable(n):
#     table= ""
#     for i in range(1, 11):
#         table += f"{n}*{i}={n*i}\n"
#     with open(f"tables/table_{n}", "w") as f:
#         f.write(table)
# for i in range(2,21):
#     generateTable(i)


# q4
# word="donkey"
# with open("file1.txt","r") as f:
#     content=f.read()
# contentNew=content.replace(word, "#####")
# with open("file1.txt", "w") as f:
#     f.write(contentNew)


# q5
# words=["donkey", "bad","ganda" ]
# with open("file1.txt","r") as f:
#     content=f.read()
# for word in words:
   

#    content=content.replace(word, "#"*len(word))
# with open("file1.txt", "w") as f:
#     f.write(content)

# q6
# with open("log.txt") as f:
#     content=f.read()
# if("python" in content):
#     print("python is present")
# else:
#     print("python is not present")


# q7
# with open("log.txt") as f:
#     lines=f.readlines()
# lineno=0
# for line in lines:
       
#    if("python" in line):
#     print("python is present in line no:  {lineno}")
#     break 
#    lineno += 1
# else:
#     print("python is not present")



# q8 create a copy of any file 



# with open("this.txt") as f:
#      content=f.read()
# with open("this_copy.txt", "w") as f:
#      f.write(content)


# q9 program to find wheather a program is identical or not 

# with open("file1.txt") as f:
#      content1=f.read()
# with open("this.txt") as f:
#    content2=f.read()
# if(content1 == content2):
#     print("yes this files are identical")
# else:
#     print("no these files are not identical")

# q10 wap to  wipe out the content of progaram

# with open("this_copy.txt", "w") as f:
#      f.write(" ")

# q11  wap to rename a file to renamed by python
 
with open("od.txt") as f:
    content = f.read()
with open("renamed_by_python.txt" , "w") as f:
    f.write("")