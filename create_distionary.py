# Program 2: Create Dictionary Using Runtime Input

student = {}

# Get the number of details
n = int(input("Enter the number of details: "))

# Get keys and values
for i in range(n):
    key = input("Enter the key: ")
    value = input("Enter the value: ")
    student[key] = value

# Display the dictionary
print("\nStudent Dictionary:")
print(student)
