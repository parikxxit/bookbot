
def word_count(name):
    return len(name.split())

def get_char_dict(name):
    word_dict = {}
    for word in name.split():
        for char in word:
            lowered_char = char.lower()
            if lowered_char in word_dict:
                word_dict[lowered_char] = word_dict[lowered_char]+1
            else:
                word_dict[lowered_char] = 1
    return word_dict

def sort_on(items):
    return items["num"]
def sort_char_dict(word_dict):
    word_dict.sort(reverse=True, key=sort_on)
    return word_dict

