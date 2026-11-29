#Declare an empty list
a=[]
#Declare a list with more than 5 items
a=['07','45','Ragu','Thala','All','is','well']
#Find the length of the list
print(len(a))
#Get the first item, the middle item and the last item of the list
b=['07','45','Ragu','Thala','All','is','well',0]
mid=len(b)//2 #to get the round off values
print(b[0],b[mid],b[-1])
#Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
c=['Ragu',25,183,'Unmarried','Coimbatore']
print(c)
#Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
IT_companies=['Facebook','Google','Microsoft','Apple','IBM','Oracle','Amazon']
print(IT_companies)#Print the list using print()
print(len(IT_companies))#Print the number of companies in the list
mid=len(IT_companies)//2
print(IT_companies[0],IT_companies[mid],IT_companies[-1])#Print the first, middle and last company
#Print the list after modifying one of the companies
IT_companies_copy=IT_companies.copy()
IT_companies[5]='Accenture'
print(IT_companies)#Print the list after modifying one of the companies
#Add an IT company to it_companies
IT_companies.append('L&T')
print(IT_companies)
IT_companies.pop()#by trying this IT_companies.append('L&T') The L%T gets added twice so using pop() method remove the last added element
#Insert an IT company in the middle of the companies list
mid=len(IT_companies)//2
IT_companies.insert(mid,'Wipro')
print(IT_companies)
#Change one of the it_companies names to uppercase (IBM excluded!)
IT_companies[4]=IT_companies[4].upper()
IT_companies[5]=IT_companies[5].lower()
print(IT_companies)
#Join the it_companies with a string '#;  '
print('#; '.join(IT_companies))
#Check if a certain company exists in the it_companies list.
does_exist='ibm'
a=does_exist in IT_companies
print(a)
#Sort the list using sort() method
IT_companies.sort()
print(IT_companies)
#Reverse the list in descending order using reverse() method
IT_companies.reverse()
print(IT_companies)
#Slice out the first 3 companies from the list
print(IT_companies[0:3])
#Slice out the last 3 companies from the list
print(IT_companies[-3:])
#Slice out the middle IT company or companies from the list
mid=len(IT_companies)//2
print(IT_companies[mid])
print(IT_companies.pop(0))#Remove the first IT company from the list
mid = len(IT_companies) // 2
print(IT_companies.pop(mid))#Remove the middle IT company or companies from the list
print(IT_companies.pop())#Remove the middle IT company or companies from the list
IT_companies.clear()#Remove all IT companies from the list
print(IT_companies)
#Destroy the IT companies list
del IT_companies
#Join the following lists:
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
Fullstack=front_end+back_end
print(Fullstack)
Full_copy=Fullstack.copy()# remove existing this Fullstack.pop(5)
idx=Fullstack.index('Redux') + 1
Fullstack[idx:idx] = ['python','sql']
print(Fullstack)

#Exercise level - 2
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()#Sort the list and find the min and max age
minimum_age=min(ages)
maximum_age=max(ages)
print(minimum_age,maximum_age)#Add the min age and the max age again to the list
#Find the median age (one middle item or two middle items divided by two)
mid=len(ages)//2
if len(ages)%2 == 0:
    median=(ages[mid-1]+ages[mid])/2
else:
    median=ages[mid]
print(median)#Find the median age (one middle item or two middle items divided by two)
#Find the average age (sum of all items divided by their number )
avg=sum(ages)/len(ages)
print(avg)
#Compare the value of (min - average) and (max - average), use abs() method
a=min(ages)-avg
b=max(ages)-avg
print(abs(a))
print(abs(b))

'''Find the middle country(ies) in the countries list'''
countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
];
mid_countries=len(countries)//2
print(countries[mid_countries])



