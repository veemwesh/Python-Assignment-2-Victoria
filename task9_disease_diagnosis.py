"""
Task 9: Disease Diagnosis Program

This program captures patient details and two symptoms,
then suggests a possible disease based on the symptoms.
"""

# a. Welcome message
print("=" * 40)
print("      Welcome to Jeshi Hospital")
print("=" * 40)

# b. Capture patient details
name = input("Enter Patient Name: ")
gender = input("Enter Gender: ")
age = int(input("Enter Age: "))
residence = input("Enter Place of Residence: ")

print("\nEnter any TWO symptoms.")

# c. Capture two symptoms
symptom1 = input("Symptom 1: ").lower()
symptom2 = input("Symptom 2: ").lower()

# d. Determine diagnosis
if (
    (symptom1 == "fever" and symptom2 == "headache") or
    (symptom1 == "headache" and symptom2 == "fever")
):
    diagnosis = "Malaria"

elif (
    (symptom1 == "fever" and symptom2 == "stomach pain") or
    (symptom1 == "stomach pain" and symptom2 == "fever")
):
    diagnosis = "Typhoid"

elif (
    (symptom1 == "cough" and symptom2 == "chest pain") or
    (symptom1 == "chest pain" and symptom2 == "cough")
):
    diagnosis = "Pneumonia"

elif (
    (symptom1 == "frequent urination" and symptom2 == "excessive thirst") or
    (symptom1 == "excessive thirst" and symptom2 == "frequent urination")
):
    diagnosis = "Diabetes"

# e. Unrecognized symptoms
else:
    diagnosis = (
        "Symptoms do not match the available diseases. "
        "Please consult a doctor for further examination."
    )

# f. Display results
print("\n" + "=" * 40)
print("         PATIENT DIAGNOSIS REPORT")
print("=" * 40)
print(f"Patient Name : {name}")
print(f"Gender       : {gender}")
print(f"Age          : {age}")
print(f"Residence    : {residence}")
print(f"Symptom 1    : {symptom1}")
print(f"Symptom 2    : {symptom2}")
print(f"Diagnosis    : {diagnosis}")
print("=" * 40)