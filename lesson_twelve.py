
#1 Creating a Simple Function

def greeting():
    print(f"Hello World!")


greeting()


#2 Function with Parameters
def greeting(name):
    print(f"Hello, {name}!")


greeting("Kadi")

# 3 Function with Return Value
def add_numbers(a, b):
    return a + b
results = add_numbers(8, 96)

print(results)


# 4 Function with Default Parameter

def greeting(name="Guest"):
    print(f"Hello, {name}!")

greeting("Alice")  # Uses provided parameter


# 5 Function with multiple parameters
def add_recipient(name, age, city):
    print(f"My name is {name}, I am {age} years old, and I live in {city}.")

add_recipient("Kadi", 25, "New York")

# 6 Functions with Conditions  

def check_age(age):
    if age >= 18:
        print("You are an adult.")
    else:
        print("You are a minor.")

check_age(20)  # Output: You are an adult.


import random

def roll_dice():
    roll = random.randint(1, 6)
    print(f"You rolled a {roll}.")


def throw_dice():
    roll_dice()  # Output: You rolled a random number between 1 and 6.
    roll_dice()  # Output: You rolled a random number between 1 and 6.

# roll_dice()  # Output: You rolled a random number between 1 and 6.

throw_dice()  # Output: You rolled a random number between 1 and 6. (twice)