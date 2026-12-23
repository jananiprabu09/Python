#Program 4: Demonstrate Different Dictionary Methods

# Create a dictionary
student = {
    "Name": "Priya",
    "Age": 19,
    "Department": "Data Science",
    "Mark": 85
}

# Display the original dictionary
print("Original Dictionary:", student)
# 1. Display all keys
print("\nDictionary Keys:", student.keys())

# 2. Display all values
print("Dictionary Values:", student.values())

# 3. Display key-value pairs
print("Dictionary Items:", student.items())

# 4. Access a value using get()
print("Student Name:", student.get("Name"))

# 5. Add a new element using update()
student.update({"City": "Madurai"})
print("\nAfter Adding City:", student)

# 6. Update an existing value
student.update({"Mark": 95})
print("After Updating Mark:", student)

# 7. Remove an element using pop()
student.pop("Age")
print("After Removing Age:", student)

# 8. Find the number of elements
print("Total Number of Elements:", len(student))
