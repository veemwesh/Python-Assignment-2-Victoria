"""
Task 7: Scientific Modules – NumPy, Pandas & Matplotlib

This program demonstrates the use of NumPy, Pandas,
and Matplotlib.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# b. NumPy: Create a 1D array of 10 numbers
numbers = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

print("1D Array:")
print(numbers)

print("\nSum:", np.sum(numbers))
print("Mean:", np.mean(numbers))

# Reshape to 2 x 5
reshaped = numbers.reshape(2, 5)

print("\nReshaped Array (2 x 5):")
print(reshaped)

print()


# c. NumPy: Element-wise arithmetic
array1 = np.array([1, 2, 3, 4, 5])
array2 = np.array([5, 4, 3, 2, 1])

print("Addition:")
print(array1 + array2)

print("\nSubtraction:")
print(array1 - array2)

print("\nMultiplication:")
print(array1 * array2)

print("\nDivision:")
print(array1 / array2)

print()


# d. Pandas: Create a DataFrame
student_data = {
    "Name": ["Alice", "Brian", "Charles", "Diana", "Victoria"],
    "Age": [20, 21, 22, 20, 22],
    "Course": [
        "IT",
        "Computer Science",
        "Business",
        "Nursing",
        "Computer Science"
    ],
    "Marks": [75, 48, 60, 82, 90]
}

df = pd.DataFrame(student_data)

print("Student DataFrame:")
print(df)

print()


# e. Filter students with marks greater than 50
print("Students with Marks > 50:")
filtered = df[df["Marks"] > 50]
print(filtered)

print()


# f. Bar chart
plt.figure(figsize=(7, 5))
plt.bar(df["Name"], df["Marks"])
plt.title("Students' Marks")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.show()


# g. Line graph
plt.figure(figsize=(7, 5))
plt.plot(df["Name"], df["Marks"], marker="o")
plt.title("Students' Marks Trend")
plt.xlabel("Student Names")
plt.ylabel("Marks")

# Save as PNG
plt.savefig("student_marks_trend.png")

plt.show()

print("Line graph saved as 'student_marks_trend.png'")