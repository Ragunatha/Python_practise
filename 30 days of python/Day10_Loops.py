#Iterate 0 to 10 using for loop, do the same using while loop.
for i in range(0,11,1):
    print("The Iteration from 0 to 10\t:\t",i)

m=0
while m <=10:
    print("The Iteration from 0 to 10 using while loop\t:\t",m)
    m = m + 1
    #Iterate 10 to 0 using for loop, do the same using while loop.
    for i in range(10,-1,-1):
        print("The Iteration from 10 to 0\t:\t",i)

    m = 10
    while m > -1:
        print("The Iteration from 10 to 0 using while loop\t:\t", m)
        m = m - 1
'''Write a loop that makes seven calls to print(), 
so we get on the output the following triangle:'''
for i in range(1,8,1):
    s='#'
    print(s*i)
#using while method
s=' '
while len(s) < 8:
    s+='#'
    print(s)
#Use nested loops to create the following:
for row in range(8):
    for col in range(8):
        print('# ',end=' ')
    print()
#Use for loop to iterate from 0 to 100 and print only even numbers
print("The list of even number:")
for i in range (0,101,2):
        print( i, end=" ")
#Use for loop to iterate from 0 to 100 and print only odd numbers
print("\nThe list of odd number:")
for i in range(1,101,2):
        print(i,end=" ")