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
'''Create fruits, vegetables and animal products tuples. 
Join the three tuples and assign it to a variable called food_stuff_tp.'''
fruits=('Apple','banana','Pomogranete','watermelon')
vegetables=('beetroot','carrots')
Animal=('Fish','chicken','mutton')
food_stuff_tp=fruits+vegetables+Animal
print(food_stuff_tp)
'''Change the about food_stuff_tp tuple to a food_stuff_lt list'''
food_stuff_lst=list(food_stuff_tp)
print(food_stuff_lst)
'''Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list'''
mid=len(food_stuff_tp)//2
print(food_stuff_tp[mid:mid+1])
mid_list=len(food_stuff_lst)//2
print(food_stuff_lst[mid_list:mid_list+1])
'''Slice out the first three items and the last three items from food_stuff_lt list'''
print(food_stuff_lst[0:3])
print(food_stuff_lst[-3:])
'''Delete the food_stuff_tp tuple completely'''
del food_stuff_tp
'''Check if an item exists in tuple:
Check if 'Estonia' is a nordic country
Check if 'Iceland' is a nordic country'''
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)