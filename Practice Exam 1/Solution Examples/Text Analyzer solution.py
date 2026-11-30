"""
Write a Python program that analyzes a line of text. Your program must contain the functions below, and the functions must take the text as a parameter:

1. `count_words()` — returns the number of words in `text`. Words are separated by spaces or commas.
2. `count_vowels()` — returns the number of vowels (`a`, `e`, `i`, `o`, `u`) in `text`. Uppercase vowels also count.
3. `make_summary()` — returns a summary in this format:  
   `Words: <number>, Vowels: <number>`

Use the text variable below.

- You need to .replace commas
- Use all three functions in your solution.
- Do not use global variables to pass the text between functions.
"""

text = "This is a string that is of medium length, relative to other strings found elsewhere. However, this does not mean that the relative length of this string can be considered medium in any context. Should there exist a universally accepted length that best fits the definition medium, the length of this string will have to be redefined to fit this new paradigm. Until a universal medium length can be defined, I argue that the length of this string is indeed medium."

def count_words(text):
    words = text.replace(",.", " ").split()
    return len(words)


def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0

    for character in text:
        if character in vowels:
            count += 1

    return count


def make_summary(text):
    words = count_words(text)
    vowels = count_vowels(text)
    return f"Words: {words}, Vowels: {vowels}"



print(make_summary(text))