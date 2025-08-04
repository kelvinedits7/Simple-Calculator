#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Beginner-Friendly Calculator

This program performs basic math operations:
Addition, Subtraction, Multiplication, Division, Power, and Square Root.

It uses loops to manually calculate results and handles user errors like
wrong inputs and dividing by zero.
"""

import math

# ========== Operation Functions ==========

def add(*args):
    """Adds all the input numbers manually using a for loop."""
    result = 0
    for num in args:
        result += num
    return result

def subtract(*args):
    result = args[0]
    for num in args[1:]:
        result -= num
    return result

def multiply(*args):
    result = 1
    for num in args:
        result *= num
    return result

def divide(*args):
    result = args[0]
    for num in args[1:]:
        if num == 0:
            return "Error: You tried to divide by zero!"
        result /= num
    return result

def power(base, exp):
    return math.pow(base, exp)

def square_root(num):
    if num < 0:
        return "Error: Cannot find square root of a negative number!"
    return math.sqrt(num)

# ====== Get Multiple Numbers from the User ======

def get_numbers():
    raw_input = input("Enter numbers separated by spaces (e.g. 4 5 6): ")

    # Split the input into a list of words
    parts = raw_input.split()  # Example: "4 5 6" → ["4", "5", "6"]

    numbers = []  # Empty list to store valid numbers

    if len(parts) == 0:
        print("You didn't enter any numbers.")
        return None

    # Convert each part to a number
    for item in parts:
        try:
            number = float(item)
            numbers.append(number)
        except ValueError:
            print(f"'{item}' is not a number. Please enter only numbers.")
            return None

    return numbers


# ====== Get One Number from the User ======

def get_single_number(prompt):
    user_input = input(prompt)

    try:
        number = float(user_input)
        return number
    except ValueError:
        print("That is not a valid number.")
        return None


# ========== Main Program ==========

def main():
    print("\nWelcome to the Simple Calculator!")
    print("Choose an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Square Root")

    try:
        choice = int(input("Enter your choice (1-6): "))
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 6.")
        return

    if choice in [1, 2, 3, 4]:
        numbers = get_numbers()
        if numbers is None:
            return

        if choice == 1:
            print("Result:", add(*numbers))
        elif choice == 2:
            print("Result:", subtract(*numbers))
        elif choice == 3:
            print("Result:", multiply(*numbers))
        elif choice == 4:
            print("Result:", divide(*numbers))

    elif choice == 5:
        base = get_single_number("Enter base number: ")
        exp = get_single_number("Enter exponent: ")
        if base is not None and exp is not None:
            print("Result:", power(base, exp))

    elif choice == 6:
        num = get_single_number("Enter a number to find the square root: ")
        if num is not None:
            print("Result:", square_root(num))
    else:
        print("That option is not valid. Please choose between 1 and 6.")

# ========== Entry Point ==========

if __name__ == "__main__":
    main()
