num1= float(input("Enter a First Number:"))
operator=input("Enter a Operator(+,-,*,/):")
num2= float(input("Enter a Sedcond Number:"))

if operator=="+":
    print("Result=",num1+num2)
elif operator=="-":
    print("Result=",num1-num2)
elif operator=="*":
    print("Result=",num1*num2)
elif operator=="/":
    if num2!=0:
        print("Result=",num1/num2)
    else:
        print("cannot divide by zero")
else:
    print("Invalid")

