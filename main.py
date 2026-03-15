from os import path
from stats import get_num_words, get_num_symbols, sort_counts
import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_to_file = sys.argv[1]
    num_words = get_num_words(get_book_text(path_to_file))
    num_symbols = get_num_symbols(get_book_text(path_to_file))
    print(f"============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_file}...")
    print(f"----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print(f"--------- Character Count -------")
    sort_counts(num_symbols)
    print(f"============= END ===============")


main()
