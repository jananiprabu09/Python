# Program 3: Remove Duplicate Elements

# Get list elements from the user
numbers = list(map(int, input("Enter numbers: ").split()))

# Convert list into a set
unique_numbers = set(numbers)

# Display the result
print("Original list:", numbers)
print("After removing duplicates:", unique_numbers)
