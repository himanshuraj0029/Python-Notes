# Inheritance - 

#1.Sinle level inheritance

'''
class Car:
    color="black"

    @staticmethod  #decorators
    def start():
        print("Car Started....")

    @staticmethod
    def stop():
        print("Car Stopped....")

class ToyotaCar(Car):
    def __init__(self,name):
     self.name=name

car1=ToyotaCar ("Fortuner")
car2=ToyotaCar ("Innova")


car1.start()
car1.stop()
print(car1.color)
print(car1.name)

car2.start()
car2.stop()
print(car2.color)
print(car2.name)'''


# 2.multi - level inheritance
'''class car:
    @staticmethod
    def start():
        print("car started....")

    @staticmethod
    def stop():
        print("car stopped....")

class toyotacar(car):
    def __init__(self,brand):
        self.brand=brand

class fortuner(toyotacar):
    def __init__(self,type):
        self.type=type

car1=fortuner("diesel")
car1.start()'''

#3.Multiple inheritance

class A:
    varA="welcome to class A"
class B:
    varB="welcome to class B"
class C(A,B):
    varC="welocme to class C"

c1=C()

print(c1.varC)
print(c1.varB)
print(c1.varA)

