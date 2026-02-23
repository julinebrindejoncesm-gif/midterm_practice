def word_frequency(book_filename):
    word_dict = {}
    special_chars = ",?.!;:\n”"
    with open(book_filename) as f:
        for line in f:
            for c in special_chars:
                line = line.replace(c, "")
            line = line.lower()
            words = line.split(" ")
            for word in words:
                #if word not in word_dict:
                  #  word_dict[word] = 1
                #else:
                  #  word_dict[word] += 1
                word_dict[word] = word_dict.get(word, 0) + 1
    return word_dict

def get_frequent_words(word_dict):
    freq_dict = {}
    freq = list(word_dict.values())
    freq.sort(reverse=True)
    freq = freq[:10]
    for frequency in freq:
        for k in word_dict:
            if word_dict[k] == frequency:
                freq_dict[k] = frequency
    return freq_dict


word_dict = word_frequency("book.txt")
print(word_dict)
print(len(word_dict))
print(get_frequent_words(word_dict))



