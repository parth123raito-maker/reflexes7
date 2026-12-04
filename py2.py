# faboccini
# n = int(input("enter number: "))
# a = 0
# b = 1
# c = 0
# while c < n :
#  a = b
# b = c
# c = a + b
# print(c)
# c += 0


# prime no checker
# n = int(input("enter a number: "))
# if n <= 1:
#     print("not prime")
# else:
#      for i in range(2,n):
#         if n % i == 0:
#             print("not prime")
#             break
#      else:
#             print("prime")


# escape sequences[\n,\r,\t,\b,\',\",\\]
# a = "\n\"hello\"\n world"
# print(a)
# b = "hello \bparth"
# print(b)


# uses of f string
# name = input("enter your Name: ")
# print(f"bad boy is > {name}")
   

# LISTING
# marks = []
# print(marks.append(input("enter 1st marks: ")))
# print(marks.append(input("enter 2nd marks: ")))
# print(marks.append(input("enter 3rd marks: ")))
# print(marks.append(input("enter 4th marks: ")))
# print(marks)

# num = [9,90,89,78]
# print(sum(num))

evens = []
odds = []
for el in range(1,101):
 if el % 2 == 0:
  evens.append(el)
else:
 odds.append(el)
 print(evens)
 print(odds)

