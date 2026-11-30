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

text = input("Please enter 3 words, seperate by comma: ")

def a_function(text = ""):
    list = text.split(",")
    if len(list) == 3:
        reverseWord = list[1]
        reverseWord = reverseWord[::-1]
        list[1] = reverseWord

        for word in list:
            print(word)
    else:
        print("You need to print 3 words, not less, not more.")
        text = input("Please enter 3 words, seperate by comma: ")
        a_function(text)

a_function(text)