class TextCleaner:
    def CleanThis(self, text):
        words = []
        capitalized = []
        word = ""
        digit_count = 0

        for character in text:
            if character.isalpha():
                if word:
                    capitalized.append(character)
                else:
                    capitalized.append(character.upper())
                word += character
            else:
                if word:
                    words.append(word)
                    word = ""
                capitalized.append(character)

            if character.isdigit():
                digit_count += 1

        if word:
            words.append(word)

        word_count = len(words)
        letter_count = sum(len(word) for word in words)
        return "".join(capitalized), words, word_count, letter_count, digit_count
