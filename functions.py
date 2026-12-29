# def fact_is(n):
#     fact = 1
#     for el in range(1,n+1):
#         fact *= el
#     return fact
# fact = fact_is(4)
# print(fact)      


# def converter(usd):
#     inr_value = 95 * usd
#     print(f"usd to inr is {inr_value}")
# converter(10)    


# def show_info(name, age):
#     print(f"my name is {name} and my age is {age}!")
# show_info("krisha", 20)
# show_info("krish", 200)


# def str_upper(str):
#     return str.capitalize()
# string_is = str_upper("pArTH")
# print(string_is)


# str_is("program")
# str_is("hello")   


# def full_name(fname, lname):
#     print(f"{fname} {lname}")

# full_name("parth", "sawadatkar")


# def enter_name(name):
#     print(f"hello {name}")
# enter_name("parth")


# def converter(euro):
#     inr = 98.85 * euro
#     print(f"{euro} EUROS = {inr} Rupees")
# converter(5)


# def even_odd(n):
#     if(n % 2 == 0):
#         return("even>", n)
#     else:
#         return("odd>", n)
# number_is = even_odd(1655)
# print(number_is)    


# def cube_off(a):
#     cube = (a ** 3)
#     return cube
# cubic = cube_of(6)
# print(cubic)


# def updated_is(num):
#     num = num + 10
#     return num
# updated_value = updated_is(896)
# print(updated_value)


# def func_is(n):
#     if(n == 0):
#         return 0
#     elif(n >= 1):
#         return n
#     else:
#         return "number is wrong"
# number = func_is(89)
# print(number)



# def vowels_count(str):
#     vowels = "aeiouAEIOU"
#     vowelscount = 0
#     cansocount = 0
#     for el in str:
#         if el in vowels:
#             vowelscount += 1
#         else:
#             cansocount += 1
#     return vowelscount, cansocount
# input_is= vowels_count("programming")
# print(input_is) 


# def calc_avg(a,b,c):
#     avg = (a+b+c)/3
#     return avg
# average = calc_avg(70,80,90)
# print(average)


# def great_is(a,b):
#     if a > b :
#         return a
#     else:
#         return b 
# great = great_is(80,90)
# print("great is:", great)


# Write get_initials(first_name, last_name) that returns the first letter of each name, in uppercase.
# def get_initials(fname, lname):
#     print(fname.capitalize(), lname.capitalize())
# get_initials("parth", "sawadatkar")    
    

# def int_name(str):
#     print(str.replace(" ", ""))
# int_name("rudra is gay")  


# numbers = [78,69,9,99]
# def min_is():
#     numbers.sort()
#     print("minimum is:", numbers[2])
# min_is()


# list1 = ["apple","banana",90,78,"anjir"]
# list2 = ["hey", "you", "know", 78, "messi", 456]
# def calc_len():
#     return len(list1), len(list2)
# length = calc_len()
# print(length)
# 
# 
# def calc_prod(a,b=90):
#     prod = a * b
#     return prod
# into = calc_prod(7)
# print(into)


# def greet(name):
#     return(f"good morning {name}")
# naav = greet("krish")
# print(naav)


# reverse the string
# def str_is(str):
#     for char in reversed(str):
#         print(char)
# str = input("enter string: ")
# str_is(str)


# def show_info(name,marks):
#  if(70<marks<100):
#   return("name is",  name,"bro is:" "pass, & his marks is" , marks)
#  else:
#   return("name is",  name,"bro is:" "FAILED, & his marks is" , marks)
# info = show_info("parth", 56)
# print(info)


# def radius_is(n):
#     pi = 3.14
#     area = (pi * (n ** 2))
#     circumcircle = (2 * pi * n)
#     return area, circumcircle
# radius = radius_is(10)
# print(radius)


# def str_is(n):
#     return n.count("y")
# str = str_is("pyyyython")        
# print(str)  


# def dict_is(dict):
#     dict = {
#         "name" : "parth",
#         "age" : 90,
#         "score": {
#             "phy": 89,
#             "chem": 90,
#             "math": 78,
#         }    }
#     return dict.keys(), dict.values(), dict.items()
# dictionary = dict_is(dict)
# print(dictionary)


# def list_is(list):
#      list = []
#      for i in range(1,30):
#        list.append(i**2)
#      return list
# listing = list_is(list)
# print(listing)