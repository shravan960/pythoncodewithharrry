# dictionary
# marks={
#     "harry":100,
#     "shravan":100,
#     "asuhtosh":12
# }
# print(marks["shravan"])
# # print(marks, type(marks))  
#  list, dictonary mutable
# string touple mutable (change)

#methods of dictionary
#1 marks.item(couple form)

# marks={
#     "harry":100,
#     "shravan":100,
#     "asuhtosh":12
# }
# print(marks.items())

#2 marks.key(left side wala)

# marks={
#     "harry":100,
#     "shravan":100,
#     "asuhtosh":12
# }
# print(marks.keys())
# print(marks.values())
# marks.update({"shravan":99})
# print(marks)
# print(marks.get("shravan2")) #print none 
# print(marks["shravan2"]) #return an 

# d={}#empty dictionary






#topic-2 sets 




# e=set() #dont use s={} as it will create an empty dictionary
  
# s={ 1,2,22,44,3,3,3,5,5,6,6,6,6}
# print(s) #order mainatin nhi karta hi uske liye list ka use karte hai
 
#methods of set 
# s={1,2,3,4,"shravan"}
# print(s, type(s))
# #a add
# s.add(23)
# print(s, type(s))

#properties of sets (unorderd, unindex, cant change item, no duplicates)

#operation add remove len claer union intersection
s1={1,45,6}
s2={7,8,71,8}
print(s1.union(s2))
print(s1.intersection(s2))