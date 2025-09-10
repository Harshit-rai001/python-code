# table of any numbers

"""for i in range(1 , 11):
    print(f"5 x {i} = {5 * i}")"""

# Add two number

"""a = int(input("Enter first number : "))
b = int(input("Enter second number :"))
sum = a + b 
print("The sum is :", sum)"""

# Find remainder when a number is divided by 2

"""num = int(input("Enter any number :"))
remainder = num % 2
print("Remainder when divided by 2 is :", remainder)"""

# check greater between two number

"""a = int(input("Enter first number :"))
b = int(input("Enter second number :"))
if (a>b):
    print("a is greater than b.")
else:
    print("b is greater than a.")"""

# Average between two number.

"""num1 = float(input("Enter first number :"))
num2 = float(input("Enter second number :"))
average = (num1 + num2 ) / 2
print ("The average is :", average)"""

# To display a user entered name followed by "Good Afternoon"

"""name = input("Enter the name :")
print("Good Afternoon " + name)"""

# Fill in a letter template with name and date

"""letter = '''Dear <|NAME|>,
You are selected !
<|DATE|>'''
name = input("Enter your name :")
date = input("Enter the date :")

letter = letter. replace("<|NAME|>", name)
letter = letter. replace("<|DATE|>", date)

print("\n", letter)"""

# Detect double space in a string

"""text = input("Enter any string: ")
if " " in text:
    print("Double space found!")
else:
    print("Double space not found!")"""


# store seven fruits in the list entered by user

"""fruits = []
for i in range(7):
    fruit = input(f"Enter fruit {i+1}: ")
    fruits.append(fruit)

print("List of seven fruits:",fruits)"""


# marks of 6 students and display them in a sorted list

"""marks = []
for i in range(6):
    mark = input(f"Enter marks of the student {i+1}: ")
    marks.append(mark)
marks.sort()
print("Sorted marks:",marks)"""

# Count the zeroes in a tuple

"""a = (4, 5, 0, 5, 43, 0, 32, 0)
zero_count = a.count(0)
print("Number of zeroes in a tuple:",zero_count)"""

# using replace function 

"""letter = '''Dear <|Name|>,
You are selected!
<|Date|>'''

print(letter.replace("<|Name|>","Harshit").replace("<|Date|","15 august 2025"))"""

# write a program to create a dictionary of hindi word with values as their english translation.
#provide user with an option to look it up!

"""words = {
    "madad": "Help",
    "billi": "Cat",
    "kutta": "Dog",
}
word = input("Enter the word you want meaning of: ")
print(words[word])"""

# Enter no is even or odd input enter by user.

"""num=int(input("Enter any number :"))
if num%2 ==0:
    print(num,"is even")
else:
    print(num,"is odd")"""

#simple intrest

"""p = int(input("Enter any number :"))
r = int(input("Enter any number :"))
t = int(input("Enter any number :"))
print("si",(p*r*t)/100)"""

# enter character is vowel or not

"""ch = input("Entera character : ")
if ch.lower() in ['a','e','i','o','u']:
    print(ch,"is a vowel.")
else:
    print(c,"is a constant.")"""

# To find the area of triangle

"""base = float(input("Enter base :"))
height = float(input("Enter height :"))
area = (base * height)/2
print("Area of triangle",area)"""

# To check enter no is prime or not

"""num = int(input("Enter any number : "))
if num <=1:
    print(num, "is not a prime number.")
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print(num, "is not prime number.")
            break
        else:
            print(num, "is a prime number.")"""

# print pattern 

# Pattern printing

n = 10  # number of rows

for i in range(1, n+1):   # loop for rows
    for j in range(1, i+1):   # loop for numbers in each row
        print(j, end=" ")
    print()   # move to next line
