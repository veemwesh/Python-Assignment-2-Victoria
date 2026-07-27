"""
Task 5: Functions in Python

This program demonstrates built-in functions, user-defined
functions, default parameters, *args, lambda functions,
and variable scope.
"""

# a. Built-in functions
numbers = [10, 5, 20, 15, 8]

print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Sorted List:", sorted(numbers))

print()

# b. User-defined function
def calculate_area(length, width):
    """Returns the area of a rectangle."""
    return length * width


area = calculate_area(8, 5)
print("Area of rectangle:", area)

print()

# c. Function with default parameters
def greet(name="Student"):
    """Greets the user."""
    print("Hello,", name)


greet()              # Uses default value
greet("Victoria")    # Uses supplied value

print()

# d. Function using *args
def add_numbers(*args):
    """Returns the sum of all numbers passed."""
    return sum(args)


print("Sum:", add_numbers(5, 10, 15))
print("Sum:", add_numbers(2, 4, 6, 8, 10))

print()

# e. Lambda function with map()
square = lambda x: x ** 2

values = [1, 2, 3, 4, 5]
squared_values = list(map(square, values))

print("Original List:", values)
print("Squared List:", squared_values)

print()

# f. Variable scope (global vs local)
count = 100   # Global variable


def update_count():
    global count
    local_value = 50   # Local variable

    print("Local Variable:", local_value)

    count += 25


update_count()

print("Global Variable after update:", count)