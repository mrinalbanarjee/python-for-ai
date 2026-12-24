first_name="Jane"
user_age=36

text=f"""
Hello my name is {first_name} and I am {user_age} years old.
"""

print(first_name)
print(user_age)

print(text)

subtotal = 230
total = subtotal * 1.07
print(f"The total is {total}")

power = 100 ** 3
print(power)

long_dash = "-" * 50
print(long_dash)

print(len(long_dash))

is_logged_in = True

age = 15
is_true = age >= 16
print(is_true)

print(100 // 3)

age = 18
has_license = True
is_drunk = True
can_drive = age >=18 and has_license and not is_drunk

print(can_drive)


day ="Saturday"

is_weekend = day == "Saturday" or day == "Sunday"

print(is_weekend)

has_ticket = True

not has_ticket

score = 85

score += 5
print(score)

name = "Jane"
sentence = f"Hi, my name is {name}."
print(sentence.title())

print(sentence.startswith("name"))

new_sentence = sentence.replace("name", "first name")
print(new_sentence)


score = 85

if(score >= 60 and score < 80):
    print("You passed the test!")
elif(score >=80 and score < 90):
    print("You did well!")
elif(score >=90 and score < 100):
    print("You did great!")
elif(score == 100):
    print("Perfect score!")
else:
    print("You failed the test.")



for i in range(10):
    print(f"Hello World! - {i}")

for j in range(5,20):
    print(f"Hello World! - {j}")


for k in range(2,20,2):
    print(f"Hello World! - {k}")


age = 18
has_license = True

my_list = ["Alice",age,True,has_license]

name =my_list[0]
print(name)

age = my_list[1]
print(age)

my_license = my_list[-1]
print(my_license)

print(my_list[0:3])

my_list[0] ="Mrinal"
my_list.append("Alice")

my_list.remove("Alice")

my_list.insert(1,"Bob")

new_name = my_list.pop(2)
print(new_name)

print(my_list)

person = {
    "name": "Jane",
    "age": 36,
    "city": "New York"
}

person["age"] = 37
print(person["name"])

person["license"]= True
print(person.get("age"))

print(person.keys())

del person["license"]

if "name" in person:
    print(f"Name is {person['name']}.")

person.update({"age": 38, "city": "Los Angeles"})

#empty tuple

empty_tuple = ()

# Tuples with items
point = (3,5)
colors = ("red", "green", "blue")

print(colors[0])


# empty set
empty_set = set()

numbers = {1, 2, 3, 4, 5}
fruits = {"apple", "banana", "orange"}

scores = [85, 90, 78, 92, 88,90]
unique_scores = set(scores)
print(unique_scores)

unique_scores.add(95)
unique_scores.remove(78)
unique_scores.discard(85)

def print_scorecard(score):
    if(score >= 60 and score < 80):
        print("You passed the test!")
    elif(score >=80 and score < 90):
        print("You did well!")
    elif(score >=90 and score < 100):
        print("You did great!")
    elif(score == 100):
        print("Perfect score!")
    else:
        print("You failed the test.")


print_scorecard(55)


def calculate_total(subtotal, tax_rate, discount):
    total = subtotal * tax_rate
    total -= discount
    return total

calculated_total = calculate_total(230, 1.07, 10)
print(f"The calculated total is ${calculated_total}")


def return_list_numbers(list_of_numbers):
    first_number = list_of_numbers[0]
    last_number = list_of_numbers[-1]
    return first_number, last_number

first_number, last_number = return_list_numbers([1, 2, 3, 4, 5])
print(f"The first number is {first_number} and the last number is {last_number}")

print(return_list_numbers([1, 2, 3, 4, 5]))

import math

print(math.sqrt(16))


from math import sqrt
square_root = sqrt(25)
print(square_root)


import random

number = random.randint(1, 10)
print(f"The random number is {number}")

from random import randint
random_number = randint(1, 100)
print(f"The random number is {random_number}")

choice = random.choice(["apple", "banana", "orange"])
print(f"The random choice is {choice}")


import datetime
today = datetime.date.today()
print(f"Today's date is {today}")


import os
current_dir = os.getcwd()
print(f"The current working directory is {current_dir}")


import json
import pandas as pd
#data ={"name": "John", "age": 30, "city": "New York"}
data = {
    'name': ["John", "Jane", "Alice"],
    'age': [30, 25, 28],
    'city': ["New York", "Los Angeles", "Chicago"]
}
json_string = json.dumps(data)
print(f"The JSON string is {json_string}")
df = pd.DataFrame(data)
print(f"The DataFrame is:\n{df}")


try:
    file = open("data.txt", "r")
    data = file.read()
except FileNotFoundError:
    print("File not found.")
finally:
    if 'file' in locals() and not file.closed:
        file.close()
    print("File closed.")