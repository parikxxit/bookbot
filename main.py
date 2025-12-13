from stats import word_count
from stats import get_char_dict
from stats import sort_char_dict
import sys

def get_book_name(name):
    path = f"./{name}"
    file_content = ""
    with open(path) as f:
        file_content = f.read()
    return file_content

def main():
    if sys.argv.__len__() != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_name = sys.argv[1]
    f_book = get_book_name(book_name)
    cnt = word_count(f_book)
    word_dict = get_char_dict(f_book)
    word_dict_arr = []
    for k, v in word_dict.items():
        word_dict_arr.append({"char":k,"num":v})
    word_dict_arr = sort_char_dict(word_dict_arr)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at books/{book_name}...")
    print("----------- Word Count ----------")
    print(f"Found {cnt} total words")
    print("--------- Character Count -------")
    for ch in word_dict_arr:
        if ch["char"].isalpha():
            print(f"{ch["char"]}: {ch['num']}")

main()
