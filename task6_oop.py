"""
Task 6: Object-Oriented Python

This program demonstrates classes, objects, inheritance,
class variables, encapsulation, and method overriding.
"""


# a. Define the Animal class
class Animal:
    species = "Animal"      # Class variable
    counter = 0             # Counts the number of objects created

    def __init__(self, name, sound, age):
        self.name = name
        self.sound = sound
        self.__age = age    # Private attribute
        Animal.counter += 1

    # b. Method to display the animal's sound
    def speak(self):
        print(f"{self.name} says {self.sound}")

    # f. Getter method
    def get_age(self):
        return self.__age

    # f. Setter method
    def set_age(self, age):
        if age >= 0:
            self.__age = age
        else:
            print("Age cannot be negative.")


# e. Subclass Dog inherits from Animal
class Dog(Animal):

    # Override the speak() method
    def speak(self):
        print(f"{self.name} the dog barks: {self.sound}")


# c. Create objects
animal1 = Animal("Cat", "Meow", 3)
animal2 = Animal("Cow", "Moo", 5)

animal1.speak()
animal2.speak()

print()

# e. Create Dog object
dog1 = Dog("Buddy", "Woof", 2)
dog1.speak()

print()

# d. Display total number of instances created
print("Total Animals Created:", Animal.counter)

print()

# f. Demonstrate encapsulation
print("Dog's Age:", dog1.get_age())

dog1.set_age(4)
print("Updated Dog's Age:", dog1.get_age())

# Attempt to set an invalid age
dog1.set_age(-1)