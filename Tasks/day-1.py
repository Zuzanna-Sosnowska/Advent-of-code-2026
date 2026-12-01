from collections import Counter
from math import prod


def get_top_ids(filepath: str, n: int) -> list:
    with open(filepath) as file:
        id_list = file.read().splitlines()
        file.close()

    id_dict = {}
    for item_id in id_list:
        id_dict[item_id] = id_dict.get(item_id, 0) + 1

    sorted_ids = sorted(
        id_dict.items(),
        key=lambda freq: freq[1],
        reverse=True
    )

    return [int(item_id[0]) for item_id in sorted_ids[:n]]


def get_bottom_ids(filepath: str, n: int) -> list:
    with open(filepath) as file:
        id_list = file.read().splitlines()
        file.close()

    id_dict = {}
    for item_id in id_list:
        id_dict[item_id] = id_dict.get(item_id, 0) + 1

    sorted_ids = sorted(
        id_dict.items(),
        key=lambda freq: freq[1],
        reverse=False
    )

    return [int(item_id[0]) for item_id in sorted_ids[:n]]


def get_top_ids_ver2(filepath: str, n: int) -> list:
    with open(filepath) as file:
        id_list = file.read().splitlines()
        file.close()

    c = Counter(id_list)
    return [int(item_id[0]) for item_id in c.most_common(n)]


def main():
    top_3_ids = get_top_ids("./day-1-input.txt", 3)
    bottom_3_ids = get_bottom_ids("./day-1-input.txt", 3)
    print(prod(top_3_ids))
    print(prod(bottom_3_ids))


if __name__ == '__main__':
    main()