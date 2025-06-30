def selection_sort(nums):
    for idx in range(0, len(nums)):
        smallest_idx = idx
        for inner_idx in range(smallest_idx+1, len(nums)):
            if nums[inner_idx] < nums[smallest_idx]:
                nums[inner_idx], nums[smallest_idx] = nums[smallest_idx], nums[inner_idx]
    return nums
