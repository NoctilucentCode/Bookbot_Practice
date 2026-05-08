### File for bookbot functions.


def find_word_count(text):
    word_count = text.split()
    return f"Found {len(word_count)} total words"

### Attempting to write a function for character frequency

def char_frequency(text):
    char_freq = {}
    for char in text:
        lower_case = char.lower()
        if lower_case in char_freq:
            char_freq[lower_case] += 1
        else:
            char_freq[lower_case] = 1
    return char_freq

### Attempting to write a function to sort dictionary


def sort_on(char_frequency):
    return char_frequency["num"]



def list_dict(char_freq):
    Character_List = []
    for char in char_freq:
        Character_List.append({"char": char, "num": char_freq[char]})
    return Character_List


def sort_dict(char_freq):
    sorted_dict = list_dict(char_freq)
    sorted_dict.sort(key=sort_on, reverse=True)
    return sorted_dict

