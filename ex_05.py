def count_descendants(tree, name):
    '''
    Рекурсивно подсчитывает количество потомков (всех уровней) для заданного имени

    Args:
        tree: словарь, где ключ - родитель, значение - список детей
        name: имя, для которого нужно найти всех потомков
    Returns:
        int: количество всех потомков (включая внуков, правнуков и т.д.)
    '''
    count = 0

    if name in tree:
        for child in tree[name]:
            count += 1
            count += count_descendants(tree, child)

    return count


def main():
    n = int(input())

    tree = {}

    for _ in range(n):
        parent, child = input().split()

        if parent in tree:
            tree[parent].append(child)
        else:
            tree[parent] = [child]

    target_name = input()

    result = count_descendants(tree, target_name)

    print(result)


if __name__ == "__main__":
    main()