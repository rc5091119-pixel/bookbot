import sys
from stats import inserting_in_list
from stats import get_num_words
from stats import get_num_char
def get_book_text(filepath):
    with open(filepath, "r") as f:
        file_contents = f.read()
    return file_contents

def main():
    if(len(sys.argv)<=1):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath=sys.argv[1]
    file_contents = get_book_text(filepath)
    num_words=get_num_words(file_contents)
#   print(f"{num_words} words found in the document")
    char_dect=get_num_char(file_contents)
    ans=inserting_in_list(char_dect)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for v in ans:
        if(v["char"].isalpha()):
            print(f"{v["char"]}: {v["num"]}")
# run program
main()

