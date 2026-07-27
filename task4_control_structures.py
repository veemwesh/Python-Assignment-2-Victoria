"""
Task 4: Control Structures – Selection & Looping

This program demonstrates the use of if-elif-else statements,
for loops, while loops, break, continue, and nested loops.
"""

# a. Grade classification
marks = int(input("Enter student marks (0-100): "))

if marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
else:
    print("Grade: F")

print()

# b. For loop with a list of fruits
fruits = ["Apple", "Banana", "Orange", "Mango", "Pineapple"]

print("List of Fruits:")
for fruit in fruits:
    print(fruit)

print()

# c. While loop to print even numbers from 1 to 10
count = 1

print("Even Numbers:")
while count <= 10:
    if count % 2 == 0:
        print(count)
    count += 1

print()

# d. Demonstrate break and continue
print("Break Example:")
for number in range(1, 11):
    if number == 6:
        print("Loop stopped at", number)
        break
    print(number)

print()

print("Continue Example:")
for number in range(1, 11):
    if number % 2 != 0:
        continue
    print(number)

print()

# e. Nested loop to print a 3x3 multiplication table
print("3 x 3 Multiplication Table")

for row in range(1, 4):
    for column in range(1, 4):
        print(row * column, end="\t")
    print()