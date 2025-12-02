# name = "alice"
# age = 25
# name = "dave"
# print(name);

# first_name = "John"
# user_age = 30

"""
This is a simple Python script that demonstrates variable assignment and printing.
"""

string = "My name is Doğan"
my_long_string = """
My Name is Doğan.
I am a software developer."""
print(string, my_long_string)

##############################################################

first_name = "Doğan"
last_name = "Keleş"
full_name = first_name + " " + last_name
long_dash = "-" * 10
print(full_name)
print(long_dash)

len(long_dash)
len(full_name)

is_logged_in = True;

age = 16
can_vote = age >= 18
print(can_vote, "because age is", age)

is_age = age == 16
print(is_age)


age = 25
has_licence = True
can_drive = age >= 18 and has_licence
print(can_drive)

is_drunk = False
can_drive = age >= 18 and has_licence and not is_drunk
print(can_drive)

score = 10
score = score + 5
score += 5
print(score)

name = "Doğan"
string = f"Hi there, my name is {name} "
print(string)

text = "Python Programming Language"
text.lower()
text.upper()
sentence = "hi my name is Doğan"
sentence.capitalize()

temperature = 25
if temperature > 25:
    print("It's a hot day")
    print("Drink plenty of water")
else: 
    print("It's not a hot day")


    score = 85
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        print("Fail")
    print(grade)



    for i in range(10):
                   print("number:", i)

    
    for i in range(10, 50, 6):
        print("number:", i)

for i in range (50, 10, -6):
    print("number:", i)

my_list = [10, 20, 30, 40, 50, "a", "b", "c", "d"]
for item in my_list:
     print(item)

my_list[6] + my_list[7] 

my_list.append("c")
print(my_list)
my_list.append("doğan")
print(my_list)
my_list.remove("doğan")
print(my_list)
my_list.insert(1, "doğan")
print(my_list)

# Information

numbers = [3, 1, 4, 1, 5, 9]
print(len(numbers))
print(numbers.count(1))
print(numbers.index(5))

# Sorting
numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)

# Copy
new_list = numbers.copy()


# Dictionary
person = {
     "name": "Alice",
     "age": 30,
     "city": "New York"
}

person["age"]
person["name"] = "Doğan"
person["licence"] = True
print(person)
del person["city"]
print(person) 

# Dictionary Methods

person = {
     "name": "Alice",
     "age": 30,
     "city": "New York"
}

# Get All Keys, Valuse, Items

print(person.keys())
print(person.values())
print(person.items())

# Check if key exists

if "name" in person:
     print("Name exists in the dictionary")

# Update Dictionary

person.update({"age":31, "city":"Los Angeles"})
print(person)


# Empty  Tuple

empty = ()

# Tuple with items

points = (3,5)
colors = "red", "green", "blue"

colors[0] = "blue"

#TypeError: 'tuple' object does not support item assignment# Set with values - both ways work


#Empty Set(careful!)
empty_set = set()

# Set with values - both ways work
numbers = {1, 2, 3, 4, 5}
fruits = set(["apple", "banana", "cherry"])

# From a list (remove duplicates)
scores = [85, 90, 85, 95, 90]
unique_scores = set(scores)

# Functions

def greet(name):
     print( (f"Hello, {name}"))

greet("Doğan")

def send_email():
     pass

def validate_password():
     pass

def check_weather(  temperature):
     if temperature > 30:
         print("It's a hot day")
     else:
         print("It's a nice day")
check_weather(35)

discount = 20

def calculate_total(price):
     tax_rate = 0.08
     discount = 10

     tax = price * tax_rate
     final_price = price + tax - discount
     print (f"Total : ${final_price}")

calculate_total(100)


def add_print(a, b):
     print(a + b)

add_print(5, 10)

def add_return(a, b):
     return a + b

add_return(5, 10)


def simple_function():
     numbers = [1, 2, 3, 4, 5]
     first_number = numbers[0]
     last_number = numbers[-1]
     return first_number, last_number

f, l, = simple_function()

print(l)

import math
math.sqrt(16)
print(math.sqrt(16))

import datetime
today = datetime.date.today()
print(today)


import os
current_dir = os.getcwd()
print(current_dir)

import json
data = '{"name": "Doğan", "age": 30}'
json_string = json.dumps(data)

if x>10:
    print("Big number")

result = 10/0