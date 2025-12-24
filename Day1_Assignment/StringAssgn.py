#1.Count the number of vowels, consonants, digits, and special characters in a given string.

def count_characters(s):
    vowels = "aeiouAEIOU"
    digits = "0123456789"
    vowels_count = consonants_count = digits_count = special_count = 0

    for char in s:
        if char in vowels:
            vowels_count += 1
        elif char in digits:
            digits_count += 1
        elif char.isalpha():
            consonants_count += 1
        else:
            special_count += 1

    return vowels_count, consonants_count, digits_count, special_count

input_string = "Password@673B&"
vowels, consonants, digits, specials = count_characters(input_string)
print(f"Vowels: {vowels}, Consonants: {consonants}, Digits: {digits}, Special Characters: {specials}")



#2.Reverse each word individually without changing the word order
def reverse_words_in_string(s):
    words = s.split()
    reversed_words = [word[::-1] for word in words]
    return ' '.join(reversed_words)

input_string = "Python basic learning course is great"
reversed_string = reverse_words_in_string(input_string)
print(reversed_string)


#3.Check whether a given string is a palindrome using indexing and slicing.

def is_palindrome(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]

input_string = "madam"
result = is_palindrome(input_string)
print(f"Is the string a palindrome? {result}")



#4.Find the frequency of each character in a string

from collections import Counter

def character_frequency(s):
    return dict(Counter(s))

input_string = ("Banana")
freq = character_frequency(input_string)
print(freq)



#5.Demonstrate string immutability by attempting to modify a character and handling the error.

def demonstrate_immutability(s):
    try:
        s[0] = 'J'
    except TypeError as e:
        return f"Error: {e}"

input_string = "hello"
result = demonstrate_immutability(input_string)
print(result)
