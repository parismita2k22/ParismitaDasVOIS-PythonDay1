#1, Find the maximum and minimum elements in a tuple

def find_max_min(t):
    maximum = t[0]
    minimum = t[0]

    for num in t:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num

    return maximum, minimum

# Example
t = (10, 20, 5, 40, 15)
max_val, min_val = find_max_min(t)
print("Maximum:", max_val)
print("Minimum:", min_val)


#2.Convert a list of tuples into a dictionary

list_of_tuples = [("a", 1), ("b", 2), ("c", 3)]
dictionary = dict(list_of_tuples)
print("Dictionary:", dictionary)


#3,Count the occurrence of an element in a tuple

def count_occurrence(t, element):
    count = 0
    for item in t:
        if item == element:
            count += 1
    return count

t = (1, 2, 3, 2, 4, 2, 5)
element = 2
print("Occurrence of", element, ":", count_occurrence(t, element))



#4. Create a tuple with mutable elements and modify the mutable data inside it

t = (1, 2, [3, 4, 5])
t[2].append(6)
print("Modified tuple:", t)



#5. Swap two tuples

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
tuple1, tuple2 = tuple2, tuple1
print("Tuple 1:", tuple1)
print("Tuple 2:", tuple2)

