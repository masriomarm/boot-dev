def binary_search(target, arr):
    low = 0
    high = len(arr) - 1

    while low <= high:
        median = (low + high) // 2
        if arr[median] == target:
            return True
        elif arr[median] < target:
            low = median + 1
        else:
            high = median - 1

    return False


def main():
    input = range(0, 100000000000)
    ret = binary_search(384, input)
    print(ret)


main()
