import requests

def download_book(url):
    """
    download a book given a url
    :param url:the url containing the book
    :return: None
    """
    print(url)
    response = requests.get(url)
    print(response.status_code)
    with open('book.txt', 'w') as f:
        f.write(response.text)

# download_book("https://www.gutenberg.org/cache/epub/1342/pg1342.txt")
#the book is here we dont want it to be downloaded every time we run the code

# 200 means success
# 400 means error

def get_3_letter_words(book_file):
    """
    Read content of the book file and print 3 letter word starting with b
    :param book_file: The filename of the book file
    :return: None
    """

    unique_words = []
    special_chars = ",?.!;”"
    with open(book_file) as f:
        for line in f:
            for c in special_chars:
                line = line.replace(c, "")
            words = line.split()
            for word in words:
                if word not in unique_words and len(word) == 3 and word[0]== "b":
                    unique_words.append(word)
    print(f"We have {len(unique_words)} unique words")
    print(unique_words)

get_3_letter_words("book.txt")