# methods - methods are function that belong to objects.
'''
class:
1.data(attributes)
2.methods

difference in method and function
function are independent.
method are dependent on object.
'''

'''class student:

    def __init__(self,name,marks,age):
        self.name=name
        self.marks=marks
        self.age=age

    def welcome(self):
        print("welcome student:",self.name)
    def get_marks(self):
        print("your marks is:",self.marks)
    def your_age(self):
        print("your age is:",self.age)

s1=student("Himanshu",82,22)
s1.welcome()
s1.get_marks()
s1.your_age()'''



# Q.Create students class that takes name&marks of 3 subject as argument in constructor.then create a method to print the average.

class student:

    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def get_avg(self):
        sum=0
        for val in self.marks:
            sum=sum+val
        print("Hi",(self.name),"your marks is:",sum/3)

s1=student("Shruti",[77,82,66])
s1.get_avg()

s1=student("himanshu",[44,87,51])
s1.get_avg()
