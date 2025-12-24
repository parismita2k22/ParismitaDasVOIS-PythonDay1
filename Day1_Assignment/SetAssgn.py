#1. Find union, intersection, difference, and symmetric difference of two sets

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference (set1 - set2):", set1 - set2)
print("Symmetric Difference:", set1 ^ set2)


#2. Remove common elements from two sets

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
common_elements = set1 & set2

set1 = set1 - common_elements
set2 = set2 - common_elements

print("Set 1 after removal:", set1)
print("Set 2 after removal:", set2)

#3. Check whether one set is a subset of another

set1 = {1, 2}
set2 = {1, 2, 3, 4}

if set1.issubset(set2):
    print("Set1 is a subset of Set2")
else:
    print("Set1 is NOT a subset of Set2")



 #4.Iterate over a set and print elements greater than a given number

s = {5, 10, 15, 20, 25}
num = 12

for element in s:
    if element > num:
        print(element)



#5. Convert a list with duplicates into a set and back to a list with unique elements

lst = [1, 2, 3, 2, 4, 1, 5]

unique_set = set(lst)
unique_list = list(unique_set)

print("Unique List:", unique_list)


