'''
                                                       Function Method


1. Call by value (Immutable Objects)----> Changes are not allowed in immutable.

In python,numbers,strings,and tuples are immutable. when you pass them to a function,changing the parameter does not change the original vaariable.

2. Call by Reffrence(Mutable Objects)----> changes are allowed in mutable.

Pyhton does not have true call by reference like c++. but lists and dictionaries are mutable, so changes inside the function affect the original object.
'''


# 1. call by value

'''def change(x):
    x=100
    print("Inside:",x)

a = 10
change(a)

print("outside:",a)'''


# Call by refference

'''def add_item(list):
    list.append(40)

numbers = [10,20,30]

add_item(numbers)
print(numbers)'''


# Swapping two number  (call by value)

'''def swap(a,b):
    temp = a
    a = b
    b = temp

    print("Inside function :",a,b)

x = 10
y = 20

swap (x,y)

print("Outside function :",x,y)'''



# Swapping two number  (call by refference)

def swap(num):
    temp = num[0]
    num[0] = num[1]
    num[1] = temp

    print("Inside function :",num)

numbers = [50,80]

swap (numbers)

print("Outside function:",numbers)
