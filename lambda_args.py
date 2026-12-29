# multiply = (lambda x,y: x * y)
# print(multiply(5,6))


# addition = (lambda x,y: x+y)
# print(addition(5,6))


# str_index = (lambda x : len(x)-1)
# print(str_index("parth is programmer"))


# numbers = [2,45,78,90]
# into_squares = list(map(lambda x: x ** 2,numbers))
# print(into_squares)


# nums =[1,2,3,4,5,6,7,8]
# odd_list = list(filter(lambda x:x % 2 != 0,nums))
# print(odd_list)



# fruits = ["apple","banana","kaju","pistachios"]
# lengths = sorted(fruits,key = lambda x : len(x))
# print(lengths)



# people = [
#     {'name': 'Alice', 'age': 25, 'occupation': 'Engineer'},
#     {'name': 'Bob', 'age': 30, 'occupation': 'Manager'},
#     {'name': 'Charlie', 'age': 22, 'occupation': 'Intern'},
#     {'name': 'Dave', 'age': 27, 'occupation': 'Designer'},
# ]

# sort = sorted(people, key = lambda x : (x['age'] ,x['occupation']))
# print(sort)



# data = {'a': 10, 'b': 20, 'c': -100000, 'd': 15}
# MIN = min(data,key = lambda x: data[x])
# print(MIN)



# listed = [23,45,68,90,76,33,0]
# filter = list(filter(lambda x: x%5 == 0 and x>50, listed))
# print(filter)


# city = ["jaipur","pune","mumobai","delhi"]
# sorting = sorted(city,key=lambda x : len(x), reverse = True)
# print(sorting)



# def avg_is(*nums):
#     avg = 0
#     for i in nums:
#         avg = i/2
#     print(avg)
# avg_is(2,4,6,8,67,90,634,36473)



# def info(**personal):
#     print("hello", personal["name"], "your age is", personal["age"])
# info(age = 19,name= "parth") 



# def info(**personal):
#     for div,dept in personal.items():
#         print(div,dept)
# info(div = "D", dept = "IT")        


# def greet(name,dept="IT",rollno = 90):
#     print(f"hi my name is {name} and my dept is {dept} also my roll no is {rollno}")

# greet("parth", rollno = 410)



# def address(**info):
#     print("name of my streeet is", info["street"], "also my home number is" ,info["number"])
# address(street = "colony no 2", number = 410)