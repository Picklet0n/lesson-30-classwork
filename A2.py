def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word [-1]:
            ctr += 1
            lst.append(word)
    print("List of words that have 2 or more characters and the first and last character are the same are: ",lst)
    return ctr

count = match_words(['abc', '392', 'sts', 'tsl', '585', '818'])
print("The number of things that have 2 or mor characters and have the first and last character the same is:", count)