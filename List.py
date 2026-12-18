#sum of number
'''list=[2,9,11,5,8]
sum=0

for i in list:
    sum=sum+i
print("Sum of number is:",sum)'''

# largest number in list

'''list=[9,56,89,3,68]
largest=list[0]

for i in list:
    if i>largest:
        largest=i

print("largest number is :",largest)'''

# smallest number in list

'''list=[9,76,87,54,79,34]
smallest=list[0]

for i in list:
    if i<smallest:
        smallest=i

print("smallest number is :",smallest)'''

# average of number

'''list=[9,5,7,4,8,3,2]
sum=0

for i in list:
    sum=sum+i

avg=sum/len(list)

print("average of number is :",avg)'''

# reverse a list

'''list=[9,6,2,4,5,8]

for i in range (len(list)-1,-1,-1):
    print(list[i],end=" ")'''

#Find the given element is found in the list or not

list=[2,5,7,0,8,4]
key=4
found=False

for i in list:
    if i == key:
        found=True
if found==True:
    print("found")
else:
    print("not found")

#find total even number in the list

list=[1,6,4,9,3,8]
count=0

for i in list:
    if i%2==0:
        count=count+1

print("count of even number is :",count)

#fid the count of positive and negative

list=[2,6,-4,8,-9,-11,1]
positive=0
negative=0

for i in list:
    if i>0:
        positive=positive+1
    elif i<0:
        negative=negative+1

print("count of positive number is :",positive)
print("count of negative number is :",negative)

