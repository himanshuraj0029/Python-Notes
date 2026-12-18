
'''def name(name):
    print("your name is",name)

name("nikhil")
name("raj")'''

# Add two number

'''def add(a,b):
    print(a+b)

add(25,52)'''

# Substraction

'''def add(a,b):
    print(a-b)

add(25,52)'''

#Find Square of Number

'''def square(n):
    return n*n

num= int(input("Enter the number:"))
result=square(num)
print(result)'''

#Even Odd

'''def Evenodd(n):
    if n%2==0:
        print("Even")
    else:
        print("odd")

Evenodd(25)
Evenodd(98)'''


#Largest of two number
'''def largest(a,b):
    if a > b:
        return a
    else:
        return b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = largest(num1, num2)

print("Largest number is:", result)'''


#largest of three number
'''def largest(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
num3 = int(input("Enter third number:"))

result = largest(num1,num2,num3)
print ("Largest number is :",result)'''


#check positive , negative and zero
'''def check_number(n):
    if n > 0:
        print("Positive number")
    elif n < 0:
        print("Negative number")
    else:
        print("zero")

n=int(input("Enter a number:"))

check_number(n)'''


# Factorial number using function

'''def fact_number(n):
    fact = 1 
    for i in range (1,n+1):
        fact = fact * i

    return fact
num= int(input("Enter the number"))

result = fact_number(num)
print(result)'''


# Reverse a sring using function

'''def reverse_string(text):
    rev = ""

    for ch in text:
        rev = ch + rev

    return rev

word = str(input("Enter a string"))
print(reverse_string(word))'''


# printing lenth by using list

cities=["patna","delhi","kolkata","pune","mumbai","chennai","noida"]
heroes = [ "irinman","thor"]

def print_len(list):
    print(len(list))

print_len(cities)
print_len(heroes)
    