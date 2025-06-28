def bubble_sort(nums):
    swapping = True
    end = len(nums)
    start = 1

    while swapping:
        swapping = False
        for i in range(start, end):
            if nums[i-1] > nums[i]:
                nums[i], nums[i-1] = nums[i-1], nums[i]
                swapping = True
        end -= 1
    return nums
