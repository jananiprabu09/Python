# Program:2 Union, Intersection and Difference of Sets

# Get elements for the first set
set1 = set(map(int, input("Enter elements of Set 1 separated by spaces: ").split()))

# Get elements for the second set
set2 = set(map(int, input("Enter elements of Set 2 separated by spaces: ").split()))

# Perform union
union_result = set1.union(set2)

# Perform intersection
intersection_result = set1.intersection(set2)

# Perform difference
difference_result = set1.difference(set2)

# Display the sets and results
print("\nSet 1:", set1)
print("Set 2:", set2)

print("\nUnion:", union_result)
print("Intersection:", intersection_result)
print("Difference (Set 1 - Set 2):", difference_result)
