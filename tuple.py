# Convert tuple to list, modify, and convert back
x = ("abc", "pqr", "xyz")
print(x)

y = list(x)
print(y)

y[1] = "qwe"
x = tuple(y)
print(x)

# Convert a list into tuple (by adding element)
thistuple = ("apple", "banana", "cherry")
print(thistuple)

y = list(thistuple)
y.append("orange")
thistuple = tuple(y)
print(thistuple)

# Add element to tuple using concatenation
thistuple = ("apple", "banana", "cherry")
y = ("orange",)
thistuple += y
print(thistuple)

# Slicing a tuple
print(thistuple[1:3])

# Loop through tuple
for item in thistuple:
    print(item)

# Delete the tuple
del thistuple