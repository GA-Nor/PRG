"""
TEXT CLEANER

Create a class called TextCleaner in text_cleaner.py. Add a method called
CleanThis(text) that returns these five results in order:

1. The text with the first letter of each word capitalized. Keep the
   remaining letters and punctuation unchanged.
2. A list of the words, keeping their original capitalization.
3. The number of words.
4. The number of letters, excluding whitespace, symbols and digits.
5. The number of digits.

A word is a sequence of letters. Whitespace, punctuation and numbers
separate words; numbers are not included in the word list. Count each digit
individually: for example, 123 contains three digits.


Expected Output
Capitalized: Today Is Day 3 Of The Month Of December. This Third Day Is Considered,By Some,The Beginning Of December.Its Too Far From The Middle Of December To Be Declared,Nearly, Christmas. However, December 24 Is Quickly Approaching, And Its Time To Put Up The Christmas Lights..
Words: ['Today', 'is', 'day', 'of', 'the', 'month', 'of', 'december', 'This', 'third', 'day', 'is', 'considered', 'by', 'some', 'the', 'beginning', 'of', 'december', 'its', 'too', 'far', 'from', 'the', 'middle', 'of', 'december', 'to', 'be', 'declared', 'nearly', 'christmas', 'However', 'december', 'is', 'quickly', 'approaching', 'and', 'its', 'time', 'to', 'put', 'up', 'the', 'christmas', 'lights']
Word count: 46
Letter count: 211
Digit count: 3
"""


#Dont change this string
text = "Today is day 3 of the month of december. This third day is considered,by some,the beginning of december.its too far from the middle of december to be declared,nearly, christmas. However, december 24 is quickly approaching, and its time to put up the christmas lights.."
#

#
#
#

print("Capitalized:",)
print("Words:",)
print("Word count:",)
print("Letter count:",)
print("Digit count:",)
