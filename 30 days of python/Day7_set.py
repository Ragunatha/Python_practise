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