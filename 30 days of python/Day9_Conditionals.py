 #Exercises: Level 1
#Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years. Output:
age=int(input("Enter your age: "))
print("Your are old enough to learn to drive" if age>=18 else f"Your are {18-age} more years to learn to drive.")
#Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age. Output:
my_age = 25
your_age = int(input("Enter your age: "))

if your_age > my_age:
    diff = your_age - my_age
    if diff == 1:
        print("You are 1 year older than me.")
    else:
        print(f"You are {diff} years older than me.")
elif my_age > your_age:
    diff = my_age - your_age
    if diff == 1:
        print("I am 1 year older than you.")
    else:
        print(f"I am {diff} years older than you.")
else:
    print("Hey buddy, we are the same age!")
'''Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, 
if a is less b return a is smaller than b, else a is equal to b. Output:'''
a=int(input())
b=int(input())
if(a>b):
    print(f"{a} is greater than {b}")
elif(a<b):
    print(f"{a} is smaller than {b}")
else:
    print(f"{a} is equal to {b}")
'''Write a code which gives grade to students according to theirs scores:'''
m=int(input())
if(90<=m<=100):
    print("A")
elif(80<=m<=89):
    print("B")
elif(70<=m<=79):
    print("C")
elif(60<=m<=69):
    print("D")
elif(0<=m<=59):
    print("F")
'''Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. If the user input is: September, October or November, the season is Autumn. December, January or February, the season is Winter. March, April or May, 
the season is Spring June, July or August, the season is Summer'''
season=input().strip()
Autumn=['september','october','november']
Winter=['december','january','february']
Spring=['march','april','may']
Summer=['june','july','august']
if(season.lower() in Autumn):
    print("Autumn")
elif (season.lower() in Winter):
     print("Winter")
elif (season.lower() in Spring):
     print("Spring")
elif (season.lower() in Summer):
     print("Summer")
else:
    print("Out of the season")
 #Alter way

 '''```sh
fruits = ['banana', 'orange', 'mango', 'lemon']
```
If a fruit doesn't exist in the list add the fruit to the list and print the modified list. 
If the fruit exists print('That fruit already exist in the list')'''
F=input()
fruits = ['banana', 'orange', 'mango', 'lemon']
if(F.lower() not in fruits):
     fruits.append(F)
     print(fruits)
else:
    print('That fruit already exist in the list')

'''        person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
 * Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
 * Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
 * If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!
 * If the person is married and if he lives in Finland, print the information in the following format:'''
 person = {
     'first_name': 'Asabeneh',
     'last_name': 'Yetayeh',
     'age': 250,
     'country': 'Finland',
     'is_married': True,
     'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
     'address': {
         'street': 'Space street',
         'zipcode': '02210'
     }
 }
if('skills' in person):
    skills=person['skills']
    m = len(skills) // 2
    print(skills[m])
    if('skills' in person):
        skills=person['skills']
        print("Python" in skills)

''' * If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), 
if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!'''
if(person.get('is_married') and person.get('country')):
     print(f"{person['first_name']} lives in {person['country']}.He is married")
else:
     print("not marrried")
#Using person.get('is_married') safely checks both that the key exists and that its value is True in a single step—and prints Asabeneh Yetayeh lives in Finland.
 # He is married.



