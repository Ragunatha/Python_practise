#Create an empty dictionary called dog
dog={}
#Add name, color, breed, legs, age to the dog dictionary
dog={
    'name':'Bruno',
    'color':'Brown',
    'breed':'country_dog',
    'legs':4,
    'age':7
}
print(dog)
#Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary
student={
    'first_name':'Ragunathan',
    'last_name':'Arumugam',
    'gender':'Male',
    'age':25,
    'martial status':'unmarried',
    'skills':['Python','C#','ML','Deeplearning','AI'],
    'country':'India',
    'city':'Coimbatore',
    'Address':"Neyveli"
}
print(len(student))#Get the length of the student dictionary
print(student.get('skills'))#Get the value of skills and check the data type, it should be a list
print(type(student.get('skills')))
#Modify the skills values by adding one or two skills
student['skills']=['Sql','neuralnetwork']#To add one or two skills to the existing list instead of replacing it, use .extend() or .append():
#Get the dictionary keys as a list
print(student.keys())
#Get the dictionary values as a list
print(student.values())
#Change the dictionary to a list of tuples using items() method
print(student.items())
#Delete one of the items in the dictionary
student.popitem()
print(student)
#Delete one of the dictionaries
del dog