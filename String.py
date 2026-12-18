#string is a sequence of character.

'''name="Himanshu"

print(name)
print(name[0])
print(name[1])
print(name[2])
print(name[-1])
print(name[-2])
print(name[1:5])
print(name[1:5:2])'''

#Print the String character  in the next line

'''name="himanshu"

for ch in name:
    print(ch)'''


# find the vowel in the string
'''text=str(input("Enter a string:"))

for ch in text:
    if ch.lower() in "aeiou":
        print(ch)'''

# find conconent
'''text=str(input("Enter a string:"))

for ch in text:
    if ch.lower() in "bcdfghjklmnpqrstvwxyz":
        print(ch)'''

# change string  lower to upper
'''text=str(input("Enter a string:"))

print(text.upper())'''

#reverse a string
'''text=str(input("Enter a string:"))
rev=""

for ch in text:
    rev=ch+rev

print(rev)'''

#copy a given string

'''text1=str(input("Enter a string:"))
text2=text1

print("original:",text1)
print("copied:",text2)'''

#palindrome number

'''text=str(input("Enter a string:"))
rev=""

for ch in text:
    rev=ch+rev

if text == rev:
    print("Palindrome")
else:
    print("Not Palindrome")'''





x="this is the text"

print(x[2])