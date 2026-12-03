class TextCleaner:
    def __init__(self, text):
        self.text = text

    def CleanThis(self, text):
        result = []
        words = []
        current_word = ""
        at_word_start = True

        for character in text:
            if character.isalpha():
                result.append(character.upper() if at_word_start else character)
                current_word += character
                at_word_start = False
            else:
                if current_word:
                    words.append(current_word)
                    current_word = ""
                result.append(character)
                at_word_start = True

        if current_word:
            words.append(current_word)

        capitalized_text = "".join(result)
        word_count = len(words)
        letter_count = sum(character.isalpha() for character in text)
        digit_count = sum(character.isdigit() for character in text)

        return capitalized_text, words, word_count, letter_count, digit_count


text = "Today is day 3 of the month of december. This third day is considered,by some,the beginning of december.its too far from the middle of december to be declared,nearly, christmas. However, december 24 is quickly approaching, and its time to put up the christmas lights.."

cleaner = TextCleaner(text)
capitalized_text, words, word_count, letter_count, digit_count = cleaner.CleanThis(text)

print(f"Capitalized: {capitalized_text}")
print(f"Words: {words}")
print(f"Word count: {word_count}")
print(f"Letter count: {letter_count}")
print(f"Digit count: {digit_count}")
