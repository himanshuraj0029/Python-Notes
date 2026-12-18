#    LOOPS - loops are used to execute a block of code repeatedly until a condition is met or all  items in a sequence are processed.The main types are  For loops and while loops 
#    Types- 1. for loops 2. while loops 3. nested loops


# for loop
'''
for i in range(10):
    print("Himanshu")

for i in range(4,20):
    print(i)

for i in range(4,20,3):
    print(i)

for i in range(-20,-2):
    print(i)

for i in range(-20,-2,2):
    print(i)

for i in range(-2,10):
    print(i)'''

# creating table
'''n=int(input("enter a number:"))
for i in range(1,11):
    print(n, "x", i, "=" , n * i)'''


#sum of Number
'''sum=0
for i in range(1,100):
    sum= sum + i
print(sum)'''

#Odd number
'''sum_odd=0

for i in range(1,11):
    if i%2!=0:
        sum_odd=sum_odd+i
print("sum of odd number is:",sum_odd)'''

#Even number
'''sum_even=0

for i in range(1,12):
    if i%2==0:
        sum_even=sum_odd+i
print("sum of even number is:",sum_even)'''

'''for i in range(2,20,2):
    print(i)'''

# Factorial number

'''n=int(input("Enter a Number:"))
fact=1

for i in range(1,n+1):
    fact= fact*i

print("Factorial =",fact)'''

#sum of number using list create

'''n=[1,2,3,4,5,6,7,8,9,10]
sum=0

for i in n:

    sum=sum+i

print("sum of number is:",sum)'''


# Reverse a string

'''input_str=str(input("Enter A Name:"))
reversed_str=""
for char in input_str:
    reversed_str=char+reversed_str
print(reversed_str)'''

#Print A Star
'''for i in range(1,10):

    for j in range (i):
        print("*",end="")
    print()'''



#                     WHILE LOOP


'''n=int(input("Enter A number:"))

fact=1
i=1

while i<= n:
    fact= fact*i
    i=i+1

print("Factorial =", fact)'''

#sum of number

'''n=int(input("Enter A number:"))
sum=0
i=1

while i <= n:
    sum=sum+i
    i=i+1

print("sum of number is:",sum)'''


#Prime number or not

num=int(input("Enter a number"))

is_prime=True

if num > 1:
    for i in range(2,num):
        if(num%i)== 0:
            is_prime=False
            break
print(is_prime)



