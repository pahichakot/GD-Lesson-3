#This code will show you random marks for 20 random students from 0 to 100
import random

list = []
list_a = []
list_b = []
list_c = []

for i in range(20):
    num = random.randint(1, 100)
    list.append(num)

print(list)

for num in list:
    if num <= 30:
        list_a.append(num)
    elif num >= 31 and num <=69:
        list_b.append(num)
    else:
        list_c.append(num)

print(list_a)
print(list_b)
print(list_c)