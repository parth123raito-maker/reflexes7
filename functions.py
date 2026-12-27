# list1 = [1,2,3]
# list2 = [4,5,6]
# list = list1 + list2
#  print(list)

# cities = ["pune","bombay","delhi","gurgaon"]
# country = ["india","usa","germany","uk","japan","russ"]
# def print_len(list):
#     print(len(list))

# print_len(cities)



# def calc_fact(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact *= i
#     print(fact)
# calc_fact(5)     


# def converter(usd):
#     inr_value = 95 * usd
#     print(f"usd to inr is {inr_value}")
# converter(10)    



# def show_info(name, age):
#     print(f"my name is {name} and my age is {age}!")
# show_info("krisha", 20)
# show_info("krish", 200)


# def str_is(n):
#     print(n.upper())

# str_is("program")
# str_is("hello")   


# def full_name(fname, lname):
#     print(f"{fname} {lname}")

# full_name("parth", "sawadatkar")


# vowel count and canso
# def countvow(string):
#     vowels = "aeiouAEIOU"
#     vowelscount = 0
#     cansocount = 0
#     for eachchar in string:
#         if eachchar in vowels:
#             vowelscount += 1
#         else:
#             cansocount += 1

#     return vowelscount, cansocount
# string = input("enter name: ")
# print(countvow(string))

# a1 = int(input("enter 1st sum: "))
# a2  = int(input("enter 2nd sum: "))
# def calc_sum(a1, a2):
#     sum = a1 + a2
#     print(sum)
# calc_sum(a1,a2)


# def enter_name(name):
#     print(f"hello {name}")
# enter_name("parth")


# def converter(euro):
#     inr = 98.85 * euro
#     print(f"{euro} EUROS = {inr} Rupees")
# converter(5)


# def even_odd(n):
#     if n % 2 == 0:
#         print("its even:", n)
#     else:
#         print("its odd:", n)
# even_odd(799)


# def cubic_is(n):
#     return(n**3)
# print(cubic_is(4))



# def update_val(x):
#     x = x + 10
#     print(x)

# update_val(20)


# def func(n):
#     if n <=0:
#         return "zero"
#     return "value=" , n
# print(func(56))



# def vowels_cansocount(str):
#     vowelscount = 0
#     consocount = 0
#     vowels = "AEIOUaeiou"
#     for eachchar in str:
#         if eachchar in vowels:
#             vowelscount += 1
#         else:
#             consocount += 1
#     return vowelscount, consocount
# str = input("enter name: ")
# print(vowels_cansocount(str))



# def calc_avg(a,b):
#     avg = (a+b)/2
#     print(avg)
# calc_avg(9,21) 




# def which_larger(a,b):
#     if a>b:
#         print("a is large")
#     else:
#         print("b is large")
# which_larger(10,89)




# Write get_initials(first_name, last_name) that returns the first letter of each name, in uppercase.

# def get_initials(fname, lname):
#     print(fname.capitalize(), lname.capitalize())
# get_initials("parth", "sawadatkar")    
    



# def int_name(str):
#     print(str.replace(" ", ""))
# int_name("rudra is gay")  


# minimmum is
# numbers = [78,69,9,99]
# def list_is(numbers):
#     print(numbers.sort(reverse = True))
#     print(numbers[-1])
# list_is(numbers)

# def calc_prod(a, b):
#     prod = a*b
#     print("prod:", prod)
#     return prod
# calc_prod(20, 7)
# 
# def calc_leng(list):
#     print("length is:", len(list))
#     return len(list)
# list = calc_leng([2, 3, 4 ,5, 10, 56, 100])
# 
# cities = ["Delhi", "Mumbai", "Pune", "pogo"]
# def print_len(list):
#  print(len(list))
# print(cities[0:4])
# print_len(cities)
# 
# print("hello\npa\"r\"th")