# __init__ function(Constructor)
'''
all classes have a function called __init__(),
which is always executed when the object is being initiated.
'''

'''class student:

    def __init__(self,name,marks,age):  #constructor creation
                                        #self is refference of object
        self.name=name
        self.marks=marks
        self.age=age

s1=student("nikhil",84,27)
print(s1.name,s1.marks,s1.age)

s2=student("Himanshu",77,22)
print(s2.name,s2.marks,s2.age)'''



'''
             Two type of constructor
    1.default constructor
    2.parameterized constructor
'''


# class and instances(object) attributes
class student:
    college_name="RCIT,BISHRAMPUR"
    name="Anand"
    def __init__(self,name,marks,age):  #constructor creation
                                        #self is refference of object
        self.name=name
        self.marks=marks
        self.age=age

s1=student("nikhil",84,27)
print(s1.name,s1.marks,s1.age)
print(s1.college_name)

s2=student("Himanshu",77,22)
print(s2.name,s2.marks,s2.age)
print(s2.college_name)

# object attribute > class attribute