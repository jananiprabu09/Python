#4.3. Display Employee Details Using Slicing
# Program to Display Employee Details Using Tuple Slicing

# Program: Demonstrating Different Tuple Slicing Operations

# Creating an employee tuple
employee = ("Ravi", 102, "Manager", 35000, "Madurai")

# Displaying the complete tuple
print("Employee Details:", employee)

# 1. Accessing the first three elements
print("First Three Elements:", employee[:3])

# 2. Accessing elements from index 2 to 3
print("Designation and Salary:", employee[2:4])

# 3. Accessing elements from index 1 to end
print("From ID to End:", employee[1:])

# 4. Accessing elements from beginning to index 2
print("First Three Details:", employee[:3])

# 5. Accessing the last two elements
print("Last Two Elements:", employee[-2:])

# 6. Accessing all elements except the first
print("Except First Element:", employee[1:])

# 7. Accessing all elements except the last
print("Except Last Element:", employee[:-1])

# 8. Accessing elements using step value 2
print("Every Second Element:", employee[::2])

# 9. Accessing elements in reverse order
print("Reverse Tuple:", employee[::-1])

# 10. Accessing elements using negative step
print("Reverse from Index 3:", employee[3:0:-1])
