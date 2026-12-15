#Declare a function add_two_numbers. It takes two parameters and it returns a sum.
def add_two_numbers(a,b):
    add=a+b#instead of using this line
    return add#optional return a+b
print(add_two_numbers(2,5))
#Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.
import math#optional from math import pi
def area_of_circle(r):
    area=math.pi*r*r# we can use pi*r**2 instead math.pi
    return area
print(area_of_circle(10))
'''Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. 
Check if all the list items are number types. If not do give a reasonable feedback'''
def add_all_nums(*num):
    add = 0
    for i in num:
        add+=i
        return add
print(add_all_nums(2,7,8,9,6,67))
