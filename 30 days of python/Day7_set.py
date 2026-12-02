# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]
#Find the length of the set it_companies
print(len(it_companies))
#Add 'Twitter' to it_companies
it_companies.add('Twitter')
it_companies.difference_update('Tesla')#To remove all those individual letters ('T', 'e', 's', 'l', 'a') that accidentally got scattered into the set,
it_companies.update(['Tesla'])
print(it_companies)
#Insert multiple IT companies at once to the set it_companies
add={'Accenture','L&T','Wipro'}
c=it_companies.union(add)
print(c)
#actually as per the requirment
it_companies.update(['cognizant','zoho','NTTData'])
print(it_companies)
#Remove one of the companies from the set it_companies
it_companies.pop()#to remove a specific company by name, use .remove('IBM') or .discard('IBM') instead.
print(it_companies)
#Join A and B
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
c=A.union(B)
print(c)
#Find A intersection B
c=A.intersection(B)
print(c)
#Is A subset of B
c=A.issubset(B)
print(c)
d=A.issuperset(B)
print(d)
#What is the symmetric difference between A and B
f=A.symmetric_difference(B)
print(f)
#Delete the sets completely
del A,B

#Convert the ages to a set and compare the length of the list and the set, which one is bigger?
age = [22, 19, 24, 25, 26, 24, 25, 24]
ages=set(age)
if (len(ages)>len(age)):
    print("set",len(ages))
else:
    print("List",len(age))
#I am a teacher and I love to inspire and teach people. How many unique words have been used in the sentence? Use the split methods and set to get the unique words.
line="I am a teacher and I love to inspire and teach people."
a=line.split()
lines=set(a)
print(lines)