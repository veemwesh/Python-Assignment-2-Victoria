"""
Task 3: Python Data Types

This program demonstrates the use of different Python data types
and common operations performed on them.
"""

# a. Integer variable
age = 22
print("Integer:", age)
print("Type:", type(age))

print()

# b. Float variable and arithmetic
price = 170.75
discount = 20.25
total = price - discount

print("Price:", price)
print("Discount:", discount)
print("Total after discount:", total)

print()

# c. Boolean variable and conditional expression
is_student = True

if is_student:
    print("The person is a student.")
else:
    print("The person is not a student.")

print()

# d. String variable
first_name = "Grace"
last_name = " Mwesh"

# Concatenation
full_name = first_name + last_name
print("Full Name:", full_name)

# Slicing
print("First 4 letters:", full_name[:4])

# Length
print("Length of name:", len(full_name))

print()

# e. List with at least 5 elements
fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]

print("Original List:", fruits)

# Append
fruits.append("Pineapple")
print("After append:", fruits)

# Remove
fruits.remove("Orange")
print("After remove:", fruits)

# Indexing
print("First fruit:", fruits[0])

print()

# f. Tuple and immutability
colors = ("Red", "Blue", "Green")

print("Tuple:", colors)

try:
    colors[0] = "Yellow"
except TypeError:
    print("Error: Tuples are immutable and cannot be modified.")

print()

# g. Set with duplicate values
numbers = {1, 2, 2, 3, 4, 4, 5}

print("Set:", numbers)
print("Duplicates are automatically removed.")

print()

# h. Dictionary with at least 3 key-value pairs
student = {
    "name": "Grace",
    "age": 22,
    "course": "Law"
}

print("Dictionary:", student)

# Access a value
print("Name:", student["name"])

# Add a new key-value pair
student["year"] = 2
print("After adding year:", student)

# Delete a key
del student["age"]
print("After deleting age:", student)

print()

# i. Type casting
number = 25
decimal = float(number)
text = str(number)
whole = int(12.9)

print("Integer:", number)
print("Converted to float:", decimal)
print("Converted to string:", text)
print("Float to integer:", whole)