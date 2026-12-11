#3.2second largest number
numbers = [25, 60, 45, 90, 75, 90, 30]

unique_numbers = list(set(numbers))
unique_numbers.sort()

#print(unique_numbers)
print("Second Largest Number:", unique_numbers[1])
