def merge_sort(nums):
    lenght = len(nums)
    if lenght < 2:
        return nums

    med = lenght // 2

    print("nums =", nums)

    left = nums[:med]
    right = nums[med:]
    print("left=", left, "right=", right)
    sorted_left = merge_sort(left)
    sorted_right = merge_sort(right)

    return merge(sorted_left, sorted_right)


def merge(first, second):
    ret = []
    index_first, index_second = 0, 0
    print("first=", first, "second=", second)

    while index_first < len(first) and index_second < len(second):
        if first[index_first] <= second[index_second]:
            ret.append(first[index_first])
            index_first += 1
        else:
            ret.append(second[index_second])
            index_second += 1

    while index_first < len(first):
        ret.append(first[index_first])
        index_first += 1

    while index_second < len(second):
        ret.append(second[index_second])
        index_second += 1

    print("merged=", ret)
    return ret


def main():
    input = [38, 27, 43, 3, 9, 82, 10]
    ret = merge_sort(input)
    print(ret)
    assert ret == sorted(input)


main()
