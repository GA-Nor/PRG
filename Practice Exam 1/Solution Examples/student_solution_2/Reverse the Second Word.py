"""
Create a function that takes in a string containing 3 words separated by commas, then reverses the letters in the second word, then prints each word on its own line. The first and third words should remain unchanged.

If the string does not contain valid input (3 words), inform the user

Ask the user to input 3 words
Call the function, passing the input

Example:
Input: hello world today

Output:
hello
dlrow
today
"""

string_word = "hello,world,today"

def reverse_word(string):
		words = [word.strip() for word in string.split(",")]
		if len(words) != 3 or any(not word for word in words):
			print("Invalid input. Please provide exactly 3 words separated by commas.")
			return

		words[1] = words[1][::-1]
		print("\n".join(words))
reverse_word(string_word)
