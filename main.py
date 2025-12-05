from stats import word_count
from stats import get_char_dict

def get_book_name(name):
    path = f"./books/{name}"
    file_content = ""
    with open(path) as f:
        file_content = f.read()
    return file_content

def main():
    f_book = get_book_name("frankenstein.txt")
    cnt = word_count(f_book)
    print(f"Found {cnt} total words")
    print(get_char_dict(f_book))

main()
