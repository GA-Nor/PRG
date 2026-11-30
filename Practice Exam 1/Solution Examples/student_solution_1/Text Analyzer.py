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


def count_words(string = ""):
   # Splits the words into a list
   letterList = string.split()

   
   #print(f"The number of words in the text is: {len(letterList)}.")
   # Returns the length of the list
   return len(letterList)

#count_words(text)

def count_vowels(string = ""):
   # List of vowels to check against
   vowels = ["a", "e", "i", "o", "u"]
   # Counter to count
   counter = 0
   # I could check for both upper and lowercase vowels, or convert everything to lower and only check that. i convert
   cleanedText = string.lower()

   # Loops through the text, if a letter is also in vowels list, +1 for counter
   for letter in cleanedText:
      if letter in vowels:
         counter += 1
   # print counter for profit
   #print(f"Amount of wovels in the text is: {counter}")
   return counter

#count_vowels(text)

def make_summary():
   print(f"Words: {count_words(text)}, wovels: {count_vowels(text)}")

make_summary()