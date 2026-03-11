def translate_phrase():
    '''
    Переводит фразу с русского на английский по заданному словарю
    :return:
    '''
    n = int(input())

    dictionary = {}

    for rus_eng_words in range(n):
        russian, english = input().split()
        dictionary[russian] = english

    phrase = input()

    words = phrase.split()

    result = []
    for word in words:
        translated = dictionary.get(word, word)
        result.append(translated)

    print(' '.join(result))


translate_phrase()