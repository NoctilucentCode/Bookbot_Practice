### Import Library

import sys
from stats import find_word_count
from stats import char_frequency
from stats import sort_dict
from stats import list_dict

### Main Code Starts Here
def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def text():
    book_text = get_book_text(sys.argv[1])
    print(book_text)

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    word_count = find_word_count(book_text)
    char_freq = char_frequency(book_text)
    sorted = sort_dict(char_freq)
    print ("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char in sorted:
        if not char["char"].isalpha():
            continue
        print(f"{char['char']}: {char['num']}")
    print("============= END ===============")

main()


