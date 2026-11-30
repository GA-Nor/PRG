"""
Create a function that takes in a string containing 3 words separated by commas, then reverses the letters in the second word, then prints each word on its own line. The first and third words should remain unchanged.

If the string does not contain valid input (3 words), inform the user

Ask the user to input 3 words
Call the function, passing the input

Example:
Input: hello,world,today

Output:
hello
dlrow
today
"""

def reverse_second_word(text):
    words = text.split(",")

    if len(words) != 3:
        print("Please enter exactly three words.")
    else:
        print(words[0])
        print(words[1][::-1])
        print(words[2])


text = input("Enter three words separated by comma: ")
reverse_second_word(text)

