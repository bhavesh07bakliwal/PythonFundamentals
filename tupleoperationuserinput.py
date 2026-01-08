
items = tuple(input("Enter elements separated by space: ").split())
print("Original tuple:", items)

temp = list(items)
print("Converted to list:", temp)

index = int(input("Enter index to modify: "))
new_value = input("Enter new value: ")
temp[index] = new_value

items = tuple(temp)
print("After modification:", items)

new_item = input("Enter an item to add: ")
items = items + (new_item,)
print("After adding item:", items)

print("Sliced tuple (1:3):", items[1:3])

print("Tuple elements:")
for item in items:
    print(item)

del items
