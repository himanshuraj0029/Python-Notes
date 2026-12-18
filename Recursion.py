
# 1 to n

'''def number(n):
    if n == 6:
     return

   
    number(n+1)
    print(n)

num1=int(input("enter the number:"))
number(num1)'''

#n to 1

'''def number(n):
    if n == 0:
     return

   
    number(n-1)
    print(n)

num1=int(input("enter the number:"))
number(num1)'''


# sum of numbers

'''def sum(n):
    if n == 0:
         return 0

    return n + sum(n-1)

num1=int(input("enter the number :"))
print(sum(num1))'''


# Factorial of number
 
'''def fact(n):
     if n == 1:
        return 1


     return n * fact(n-1)

fact1=int(input("enter the number :"))
print(fact(fact1))'''

# square of number

def square(n):
    if n == 0:
        return 0
    return square(n - 1) + 2*n - 1

num1 = int(input("Enter number: "))
print(square(num1))



# odd even
'''def odd_even(n):
   if n == 0:
      return "Even"
   elif n == 1:
      return "odd"
   else:
      return odd_even(n-2)
num = int(input("Enter the number:"))
print(odd_even(num))'''


# fibonnaci series
'''def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Enter number of terms: "))

for i in range(n):
    print(fibonacci(i), end=" ")'''






# prime number