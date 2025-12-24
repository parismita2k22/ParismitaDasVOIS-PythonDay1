#1.Remove duplicate elements from a list without using set

def remove_duplicates(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

numbers = [1, 2, 3, 2, 4, 1, 5]
print("List without duplicates:", remove_duplicates(numbers))


#2.Create a new list containing only even numbers using list comprehensionCreate a new list containing only even numbers using list comprehensionCreate a new list containing only even numbers using list comprehensionCreate a new list containing only even numbers using list comprehensionCreate a new list containing only even numbers using list comprehensionCreate a new list containing only even numbers using list comprehension

numbers = [13, 20, 36, 41, 59, 62, 75, 83]
even_numbers = [num for num in numbers if num % 2 == 0]

print("Even numbers:", even_numbers)

#3.Find the second largest element in a list

def second_largest(lst):
    unique_list = list(set(lst))
    unique_list.sort(reverse=True)
    return unique_list[1]

numbers = [10, 51, 4, 45, 78, 99]
print("Second largest element:", second_largest(numbers))


#4.Create a nested list and calculate the sum of each inner list

nested_list = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]

for inner_list in nested_list:
    print("Sum:", sum(inner_list))


#5.Demonstrate shallow copy and deep copy of a list with mutable elements

import copy

original_list = [[1, 2], [3, 4]]

shallow_copy = copy.copy(original_list)

deep_copy = copy.deepcopy(original_list)

original_list[0][0] = 100

print("Original List:", original_list)
print("Shallow Copy:", shallow_copy)
print("Deep Copy:", deep_copy)

