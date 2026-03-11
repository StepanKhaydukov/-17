def words_counter():
    '''
    Выводит слова в порядке уменьшения частоты вхождения
    :return:
    '''
    text = input()
    words = text.split()
    dictionary = {}

    for word in words:
        if word in dictionary:
            dictionary[word] += 1
        else:
            dictionary[word] = 1

    sorted_words = sorted(dictionary, key=lambda x: dictionary[x], reverse=True)

    for word in sorted_words:
        print(word)


words_counter()