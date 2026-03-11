def find_antonym():
    '''
    Находит антоним для указанного слова
    :return:
    '''
    n = int(input())

    antonyms = {}

    for _ in range(n):
        word1, word2 = input().split()
        antonyms[word1] = word2
        antonyms[word2] = word1

    search_word = input()

    result = antonyms.get(search_word, search_word)

    print(result)


find_antonym()