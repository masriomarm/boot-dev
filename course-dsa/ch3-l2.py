def find_max(nums):
    ret = float("-inf")
    for num in nums:
        if num > ret:
            ret = num
    return ret
