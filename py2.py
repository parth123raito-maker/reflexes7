# add = 0
# i = 1
# while i <= 10:
#     add += i
# else:
#     print(add)
#     i += 1
# 
n = int(input("enter number: "))
a = 0
b = 1
c = 0
while c < n :
 a = b
b = c
c = a + b
print(c)
c += 1