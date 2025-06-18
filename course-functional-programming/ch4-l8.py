def sum_nested_list(lst: list):
    if not len(lst):
        return 0

    if isinstance(lst[0], int):
        return lst[0] + sum_nested_list(lst[1:])
    if isinstance(lst[0], list):
        return sum_nested_list(lst[0]) + sum_nested_list(lst[1:])


def main():
    input = [5, [6, 7], [[8, 9], 10]]

    ret = sum_nested_list(input)
    print(ret)


main()
