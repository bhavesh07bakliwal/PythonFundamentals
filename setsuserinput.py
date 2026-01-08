# Taking set input from user
set1 = set(input("Enter elements of Set 1 (space separated): ").split())
set2 = set(input("Enter elements of Set 2 (space separated): ").split())

print("Set 1:", set1)
print("Set 2:", set2)

# Union
union_set = set1.union(set2)
print("Union:", union_set)

# Intersection
intersection_set = set1.intersection(set2)
print("Intersection:", intersection_set)

# Difference
difference_set = set1.difference(set2)
print("Difference (Set1 - Set2):", difference_set)

# Symmetric Difference
symmetric_diff = set1.symmetric_difference(set2)
print("Symmetric Difference:", symmetric_diff)

# Add element
new_item = input("Enter element to add to Set 1: ").strip()
set1.add(new_item)
print("Set 1 after add():", set1)

# Remove element
remove_item = input("Enter element to remove from Set 1: ").strip()
if remove_item in set1:
    set1.remove(remove_item)
    print("Set 1 after remove():", set1)
else:
    print("Item not found in Set 1")

# Clear set
set1.clear()
print("Set 1 after clear():", set1)