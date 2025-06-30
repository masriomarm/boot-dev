def quick_sort(nums, low, high):
    if low < high:
        middle = partition(nums, low, high)
        quick_sort(nums, low, middle - 1)
        quick_sort(nums, middle +1 , high)


def partition(nums, low, high):
    pivot = nums[high]
    i = low -1
    for j in range(low,high + 1):
        if nums[j] < pivot or j == high:
            i += 1
            nums[i], nums[j] = nums[j], nums[i]
    return i


def main():
    input = [9, 6, 2, 1, 8, 7]
    quick_sort(input, 0, len(input)-1)
    print(input)


main()
