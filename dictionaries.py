# check in statement
# statement = input("enter a comment:")
# c1 = "not scam"
# c2 = "subscribe"
# c3 = "like this"
# c4 = "earn money"
# if ((c1 in statement) or (c2 in statement) or (c3 in statement) or (c4 in statement)):
#     print("its a scam")
# else:
#     print("not a scam")

# str = "programmiopn"
# if len(str) <= 10:
#     print("yes")
# else:
#     print("not")

# state = input("enter a comment: ")
# b = "bihar"
# if(b in state):
#     print("yes its talking about")
# else:
#     print("no")

# check present or not
# l = ["harry", "soham", "sahil", "parth"]
# for el in l:
#     if(el.startswith("p")):
#         print(f"welcome {el} ")
#     else:
#         print(f"bhag jaa {el} ")

# reversed the loop
# n = int(input("enter number: "))
# for el in reversed(range(1,11)):
#     print(el * n)
# 
# sorting and 2nd largest value
# a = [1,45,56,78,43,12,0]
# a.sort()
# print(a, f"2nd largest is {a[-2]}")
# 
# import random
# list = []
# list.append(random.randint(1,100))
# list.append(random.randint(100,201))
# print(list)
# 
# ATM PROBLEMS
# atmpin = 1234
# pin = int(input("enter a pin: "))
# if pin == atmpin:
#     print("matches")
# else:
#     print("not match")
# 
# balance checking
# pin = int(input("enter a pin: "))
# atmpin = 1234
# balance = 10000
# with_d = int(input("enter a with_d: "))
# if pin == atmpin:
#     print("welcome")
#     balance -= with_d
#     print("Balance:", balance)
# else:
#     print("calling police...!")     
# 
# language = {}
# language["phy"] = int(input("enter physics marks: "))
# language["chem"]= int(input("enter chem marks: "))
# language["math"] = int(input("enter maths marks: "))
# language["bio"] = int(input("enter bio marks: "))
# print(language)
# 
# dictionary listing of marks
# dict = {}
# name= input("enter student1: ")
# marks= input("enter marks: ")
# dict.update({name: marks})
# name = input("enter student2: ")
# marks = input("enter marks: ")
# dict.update({name: marks})
# name = input("enter student3: ")
# marks = input("enter marks: ")
# dict.update({name: marks})
# name = input("enter student4: ")
# marks = input("enter marks: ")
# dict.update({name: marks})
# print(dict)


# hin_eng translator
# dictionary = {}
# hin1 = input("enter 1st hindi name: ")
# eng1 = input("enter 1st eng name: ")
# dictionary.update({hin1: eng1})
# hin2 = input("enter 2st hindi name: ")
# eng2 = input("enter 2st eng name: ")
# dictionary.update({hin2: eng2})
# print(dictionary)

# dict = {}
# sub1= input("enter 1st sub: ")
# marks1= input("enter 1st marks: ")
# dict.update({sub1 : marks1})
# sub2= input("enter 2nd sub: ")
# marks2= input("enter 2nd marks: ")
# dict.update({sub2 : marks2})
# sub3= input("enter 3rd sub: ")
# marks3= input("enter 3rd marks: ")
# dict.update({sub3 : marks3})
# print(dict)
# 
# how to remove item from a dictionary
# dict = {
#     "name": "Alice", 
#     "age": 30
#         }
# dict.update({"age": 45,
#               "name": "krish",
#               "score": 90})
# del(dict["age"])
# print(dict)

# list1 = [1,2,3]
# list2 = [4,5,6]
# list = list1 + list2
# print(list)