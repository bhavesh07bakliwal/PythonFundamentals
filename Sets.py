myset = {"apple", "banana", "cherry", True, 1, 2}
print(myset)

myset.add("apple")
print(myset)

for x in myset: # acessing the Sets
    print(x)

myset.remove("banana")
print(myset)   

myset.discard("cherry")
print(myset)

#myset.clear()
#print(myset)
set1 = {"a","b","c",3}
set2 = {1,2,3}
set3 = set1.union(set2)
print(set3)
set3= set1.update(set2)
print(set3)

set4 = set1.interesection(set2)
print(set4)


set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}

myset = set1 | set2 | set3 | set4
print("Union using | operator:", myset)