#Unique Elements 
def unique_elements(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

#List 
def rotate_list(lst, k):
    if not lst or k <= 0:
        return lst
    k = k % len(lst)  # Handle cases where k > len(lst)
    return lst[-k:] + lst[:-k]

#Find Longest 
def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len)

def sum_of_digits(num):
    return sum(int(digit) for digit in str(num))

# character frequency
def char_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq

# number divisible by 3 or 5
def numbers_divisible():
    result = [num for num in range(1, 101) if (num % 3 == 0 or num % 5 == 0) and not (num % 3 == 0 and num % 5 == 0)]
    return result

#reverse words
def reverse_words(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    return ' '.join(reversed_words)

#diamond pattern
def print_diamond(n):
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))
    for i in range(n - 1):
        print(" " * (i + 1) + "*" * (2 * (n - i - 1) - 1))

#Vowel
def count_consonants(s):
    vowels = 'aeiouAEIOU'
    return sum(1 for char in s if char.isalpha() and char not in vowels)

#random
import random

def guessing_game():
    secret_number = random.randint(1, 10)
    while True:
        guess = int(input("Guess the number: "))
        if guess == secret_number:
            print("Correct! You guessed it.")
            break
        else:
            print("Wrong, try again.")

