list = ["cricket", "football", "Hockeeey"]
print(len(list))

# Accessing the element
print(list[0])
print(list[-1])  # negative indexing

list1 = [1,2,3,4,5,6,7,8,9]
print(list1[2:5])

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:])

# change the items in the list
thislist[1] = "pineapple"
print(thislist)

thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)

# list operations
list1.append(19)
print(list1)

thislist.append("strawberry")
print(thislist)

list1.insert(2, 13)
print(list1)

# Remove the item
list1.remove(4)
print(list1)

list1.pop()
print(list1)

thislist.reverse()
print(thislist)


#### Creating a list
fruits = ["apple", "banana", "cherry", "banana"]
print("Original List:", fruits)

# append()
fruits.append("mango")
print("After append():", fruits)

# clear() - 
temp = fruits.copy()
temp.clear()
print("After clear():", temp)

# copy()
fruits_copy = fruits.copy()
print("Copy of list:", fruits_copy)

# count()
print("Count of 'banana':", fruits.count("banana"))

# extend()
more_fruits = ["orange", "kiwi"]
fruits.extend(more_fruits)
print("After extend():", fruits)

# index()
print("Index of 'apple':", fruits.index("apple"))

# insert()
fruits.insert(2, "watermelon")
print("After insert():", fruits)

# pop()
removed_item = fruits.pop()
print("After pop():", fruits)
print("Popped item:", removed_item)

# remove()
fruits.remove("banana")
print("After remove():", fruits)

# reverse()
fruits.reverse()
print("After reverse():", fruits)

# sort()
fruits.sort()
print("After sort():", fruits)

