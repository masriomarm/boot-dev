def insertion_sort(nums):
    print(nums)
    for i in range(1,len(nums)):
        j = i
        print(nums[i])
        while(j > 0 and nums[j-1] > nums[j]):
            print(nums[j], nums[j-1])
            nums[j-1], nums[j] = nums[j], nums[j-1]
            j -= 1
        print(nums)

    return nums


def main():
    input = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    print(insertion_sort(input))


main()
