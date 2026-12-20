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
'''Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. 
Write a function which converts °C to °F, convert_celsius_to-fahrenheit.'''
def convert_celsius_to_fahrenheit(c):
    F=(c*9/5)+32
    return F
print(convert_celsius_to_fahrenheit(56))
'''
Write a function called check-season, it takes a month
 parameter and returns the season: Autumn, Winter, Spring or Summer.'''
def check_season(month):
    m=month.strip().lower()
    Spring = ['january','february','march']
    Summer = ['april', 'may', 'june']
    Autumn = ['july', 'august', 'september']
    winter = ['october', 'november', 'december']
    if m in Autumn:
        return 'Autumn'
    if m in winter:
        return 'winter'
    if m in Spring:
        return 'Spring'
    if m in Summer:
        return 'Summer'
print(check_season(month='July'))
'''Write a function called calculate_slope which
return the slope of a linear equation'''
def calculate_slope(*args):
    x1,y1,x2,y2=args
    if (x2-x1)==0:
        return "The Slope cannot be determined because of staying in the same point"
    slope=(y2-y1)/(x2-x1)
    return slope
print(calculate_slope(2,35,7,5))
'''Quadratic equation is calculated as follows: ax² + bx + c = 0. 
Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn.'''
import cmath
def solve_quadratic_eqn(*args):
    a,b,c=args
    discriminant=(b**2)-4*a*c
    x1 = -b - cmath.sqrt(discriminant)
    x2 = -b + cmath.sqrt(discriminant)
    return (x1,x2)
print(solve_quadratic_eqn(50,6,3))
'''Declare a function named print_list.
 It takes a list as a parameter and it prints out each element of the list.'''
#def print_list(*args):
#    l=[]
#    for i in args:
#        l.append(i)
#    return l
#print(print_list(7,8,6,'Ragu',2001))

def print_each_list(list):
    for i in list:
        print(i)
print_each_list([7,8,6,'Ragu',2001])
'''Declare a function named reverse_list.
It takes an array as a parameter and it returns the reverse of the array (use loops).'''
def reverse_list(arr=[7,99,5,3,24,6,1,6]):
    reverse_list = []
    for i in range(len(arr)-1,-1,-1):
        reverse_list.append(arr[i])
    return reverse_list
print(reverse_list())
'''Declare a function named capitalize_list_items.
It takes a list as a parameter and it returns a capitalized list of items
'''
def capitalize_list_items(list=['Ragu','natha','Learning','python','To','Become','AI','enginer']):
    capitalize = []
    for i in list:
        capitalize.append(list)
        return capitalize
print(capitalize_list_items())
'''Declare a function named add_item. It takes a list and an item parameters. 
It returns a list with the item added at the end.'''
len=list(map(int,input("Enter the number to get the list:").split()))
def add_item(len,item):
    a=len.copy()
    a.append(item)
    return a
print(add_item(len,5))
'''Declare a function named remove_item. 
It takes a list and an item parameters. It returns a list with the item removed from it.
'''
sen=list(map(int,input("Enter the number which should be refelected as input: ").split()))
def remove_item(sen,item):
    a=sen.copy()
    a.remove(item)
    return a
print(remove_item(sen,9))
'''Declare a function named sum_of_numbers. 
It takes a number parameter and it adds all the numbers in that range.'''


