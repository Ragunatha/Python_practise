Empty_tuple=()#creating the empty tuple
#Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
siblings=('Krithika','Karthikeyan','Ramachadran')
print(siblings)
#Join brothers and sisters tuples and assign it to siblings
sister=('Krithika',)
brother=('Karthikeyan','Ramachandran')
Siblings=brother + sister
print(Siblings)
#Modify the siblings tuple and add the name of your father and mother and assign it to family_members
family_members = ('Arumugam','Abiramasundari',)
family_members = family_members + Siblings
print(family_members)
#Unpack siblings and parents from family_members
member1,member2,*rest=family_members
print(member1)
print(member2)
print(rest)