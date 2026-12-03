"""Example solution for the Text Cleaner task."""

from text_cleaner import TextCleaner

text = "Today is day 3 of the month of december. This third day is considered,by some,the beginning of december.its too far from the middle of december to be declared,nearly, christmas. However, december 24 is quickly approaching, and its time to put up the christmas lights.."
cleaner = TextCleaner()
capitalized, words, word_count, letter_count, digit_count = cleaner.CleanThis(text)

print("Capitalized:", capitalized)
print("Words:", words)
print("Word count:", word_count)
print("Letter count:", letter_count)
print("Digit count:", digit_count)
