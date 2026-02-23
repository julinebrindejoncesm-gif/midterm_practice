def get_4_letter_words(book_file):
    """
    Read content of the book file and print 3 letter word starting with b
    :param book_file: The filename of the book file
    :return: None
    """

    unique_words = []
    special_chars = ",?.!;”_"
    with open(book_file) as f:
        for line in f:
            for c in special_chars:
                line = line.replace(c, "")
            words = line.split()
            for word in words:
                if word not in unique_words and len(word) == 4 and word[0]== "f":
                    unique_words.append(word)
    print(f"We have {len(unique_words)} unique words")
    print(unique_words)

get_4_letter_words("book.txt")

