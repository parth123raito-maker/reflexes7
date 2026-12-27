# n = int(input("enter a number: "))
# add = 0
# for i in range(1,n):
#     add += i
#     print("ADD:", add)

# add = 0
# for i in range(1,16):
#     add += i
#     print("sum:", add)

# num = (1,2,3,4,5)
# for i in num:
#     if i %2  != 0:
#         print(i)
# 
# for i in range(1,11):
#     if i %2 != 0:
#         print("num:", i)
# 
# for i in range(1,16,2):
#     print(i)

# # sum of even numbers till n
# add = 0
# for el in range(0,11,2):
#     add += el
#     print(add)

# table
# n = int(input("enter a number: "))
# for el in range(1,11,1):
#     print("table:", el * n)

# reverse the loop
# num = (1, 2, ,3, 0)
# for numb in reversed(num):
#     print(numb, end = " ")

# 
# addition
# add = 0
# for el in range(1,21):
#     print("skip")
#     add += el
#     print(el, add, end = " ")
# else:
#     print("found")

# even  number add till 20
# add = 0
# for num in range(0,21,2):
#     print("skip")
#     add += num
#     print("sum:", add)
# else:
#     print("found it", end = " ")

# table of num with continue statement
# n = int(input("enter number: "))
# i = 0
# while i <= 15:
#     if 11 <= i <= 15:
#         continue
#     print("table:", i * n)
#     i += 1
# 
# print info in the list
# student = []
# student.append(input("enter name: "))
# student.append((int(input("enter marks: "))))
# student.append(input("enter branch: "))
# print(student)

# slicing
# text = "pROGRAMMING"
# print(text[2])
# print(text[1:5])
# print(text.lower())
# print(text.replace("M", "X"))
# print(text.upper())
# print(text.capitalize())

# conditons sAtisfy
# num = (int(input("enter a number: ")))
# if 10 <= num <= 50 and num % 5 == 0:
#     print("its betwn range and divisible")
# else:
#     print("not satisfy")

# Write a Python program to generate a random integer between 1 and 100, inclusive. Ask the
# user to enter a number and display the generated number and the absolute difference
# between the two numbers.
# import random
# num = random.randint(1,100)
# num2 = int(input("enter number : "))
# diff = abs(num-num2)
# print("random_no_is:", num)
# print("diff_is:", diff)

# import random
# number = random.randint(10, 50)
# import math
# result = math.sqrt(number)
# print("Number:", number)
# print("Square root:", result)
# 
# for num in range(1,21):
#     if num % 3 == 0:
#         continue
#     if num == 17:
#         break
#     print(num)

# revsed the str
# num = (1,2,5,6,7,0)
# for el in reversed(num):
#     print(el, end = " ")

# 
# nums = (1,2,4,6,11,20)
# for el in nums:
#     # print(el ** 2)
#     print(el, end = "  ")

# 
# for i in range(1,16,2):
#     print(i)

# pairing of two loops
# fruits = ("apple", "strawberry", "mango")
# vegies = ("palak", "paneer", "potato") 
# for x in fruits:
#     for y in vegies:
#         print(x,y)

# pos count
# numbers = (1,-2,3,-4,5,6,-7,-8,9,20,0)
# positive_count = 0
# for num in numbers:
#     if num > 0:
#         positive_count += 1
# 
#         print("count:", positive_count)    
# 
# 
# to find non repetive charcter
# stri = "messi"
# for num in stri:
#     if stri.count(num) == 1:     
#         print("char is:", num)
#         # break '''only gives m'''

# # ask input
# while True:
#     num = int(input("enter number: "))
#     if 1 <= num <= 10:
#         print("found")
#         break
# else:
#     print("not found")
# 
# add = 0
# for el in range(1,21):
#     print("skip")
#     add += el
#     print(el, add, end = " ")
# else:
#     print("found")

# even  number add till 20
# add = 0
# for num in range(0,21,2):
#     print("skip")
#     add += num
#     print("sum:", add)
# else:
#     print("found it", end = " ")

# table of num with continue statement
# n = int(input("enter number: "))
# i = 0
# while i <= 15:
#     if 11 <= i <= 15:
#         continue
#     print("table:", i * n)
#     i += 1

# print info in the list
# student = []
# student.append(input("enter name: "))
# student.append((int(input("enter marks: "))))
# student.append(input("enter branch: "))
# print(student)

# slicing
# text = "pROGRAMMING"
# print(text[2])
# print(text[1:5])
# print(text.lower())
# print(text.replace("M", "X"))
# print(text.upper())
# print(text.capitalize())

# conditons sAtisfy
# num = (int(input("enter a number: ")))
# if 10 <= num <= 50 and num % 5 == 0:
#     print("its betwn range and divisible")
# else:
#     print("not satisfy")

# import random
# num = random.randint(1,100)
# num2 = int(input("enter number : "))
# diff = abs(num-num2)
# print("random_no_is:", num)
# print("diff_is:", diff)

# import random
# number = random.randint(10, 50)
# import math
# result = math.sqrt(number)
# print("Number:", number)
# print("Square root:", result)


# for num in range(1,21):
#     if num % 3 == 0:
#         continue
#     if num == 17:
#         break
#     print(num)
# 
# 
# faboccini series
# n = int(input("enter a number: "))
# a = 0
# b = 1
# c = 0
# while c < n:
#     a= b
#     b=c
#     c= a + b
#     print(c, end = " ")
#     c += 1
# 
# prime no checker
# num = int(input("enter a number: "))
# if num == 1:
#     print("not a prime")
#     if num > 1:
#      for i in range(2,num):
#         if num % i == 0:
#             print("not a prime")
#             break
#         else:
#             print("prime no")
# 
# swapping of two variables
# a = 90
# b = 99
# temp = a
# a = b
# b = temp
# print(a)
# print(b)
# 
# km to miles
# num = int(input("enter a km: "))
# miles = 0.62 * num
# print("miles is:", miles)
# 
# leap year date is valid or not from 2000
# day = int(input("enter day: "))
# month = int(input("enter month: "))
# year = int(input("enter year: "))
# if(0 < day <= 31 and 0 < month <= 12 and 2000 <= year <= 2026 and year % 4 == 0):
#  print("date is valid")
# else:
#  print("invalid date")   


# average to first n numbers
# avg = 0
# for el in range(1,11):
#     avg = el/2
#     print(avg)
# 
# # List methods
# list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# list.append(120)
# print(list)
# list.pop(3)
# print(list)
# list.remove(81)
# print(list)
# list.insert(4, 120)
# print(list)

# evens = []
# odds = [] 
# for i in range(1,11):
#     if i % 2 == 0:
#         evens.append(i)
#     else:
#         odds.append(i)
# print(evens)
# print(odds)  


# escape sequences[\n,\r,\t,\b,\',\",\\]
# a = "\n\"hello\"\n world"
# print(a)
# b = "hello \bparth"
# print(b)


# uses of f string
# name = input("enter your Name: ")
# print(f"bad boy is > {name}")