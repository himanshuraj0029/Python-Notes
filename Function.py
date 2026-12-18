#                                                    Function
'''In python , a function is a reusable block of code that perform a specific task.
Function help make your code organized,reusable,and easier to maintain, it is executed when we call. '''

'''Types Of Function
1. No Arguments,No Return Value'''

'''def greet():
    print("Himanshu RAj")
greet()'''

'''2. Arguments , NO return value'''

'''def add(a,b):
    print(a+b

add(10,35)
add(59,54)'''

'''3. No Arguments with return value'''

'''def add():
    a=10
    b=20
    return a+b

result = add()
print(result)'''

'''4. Arguments with return value'''

'''def add(a,b):
    return a+b

result = add(35,55)
print(result)'''


# Defualt argument

def average(a=9,b=1):
    print("the average is :",(a+b)/2)

average(15,5)