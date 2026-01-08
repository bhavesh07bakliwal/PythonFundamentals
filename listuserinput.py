# Taking list input
items = input("Enter items separated by space: ").split()
print("Original items:", items)

# append()
new_item = input("Enter the new item to be added: ")
items.append(new_item)
print("Updated items:", items)

# copy()
items_copy = items.copy()
print("Copied items:", items_copy)

# insert()
index = int(input("Enter the index to insert: "))
value = input("Enter the item to be inserted: ")
items.insert(index, value)
print("After insertion:", items)

# remove()
remove_item = input("Enter the item to be removed: ")
if remove_item in items:
    items.remove(remove_item)
    print("After removing:", items)
else:
    print("Item not found")

# index()
index_item = input("Enter the item to find index: ")
if index_item in items:
    print("Index of the item is:", items.index(index_item))
else:
    print("Item not found in the list")

# pop()
pop_index = int(input("Enter the index to be popped: "))
items.pop(pop_index)
print("After popping:", items)

# clear()
items.clear()
print("After clearing():", items)