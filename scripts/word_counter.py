def word_counter():
    sentence=input("enter a sentence")
    words=sentence.split()
    words_len=len(words)
    sentence_len=len(sentence)

    print("Total words",words_len)
    print("Total characters",sentence_len)

word_counter()