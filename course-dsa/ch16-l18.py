def subset_sum(nums, target):
    return find_subset_sum(nums, target, len(nums) - 1)


def find_subset_sum(nums, target, index):
    # If the target is 0, return True.
    if target == 0:
        return True
    # If the index is less than 0 and the target is not 0, return False.
    if index < 0 and target != 0:
        return False
    # If the number at the current index is greater than the target, call the helper function with the same target but with the index decremented by 1, and return the result, we're done.
    if nums[index] > target:
        return find_subset_sum(nums, target, index - 1)
    # Otherwise, call the helper function with the same target and index decremented by 1, and save the result.
    else:
        result1 = find_subset_sum(nums, target, index - 1)
        # Also, call the helper function with the target reduced by the value of the current element and the index decremented by 1
        result2 = find_subset_sum(nums, target - nums[index], index - 1)
        # If either of these calls returns True, return True. Otherwise, return False.
        if result1 or result2:
            return True
        else:
            return False
