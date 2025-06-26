from functools import reduce


def sum(nums):
    ret = reduce(lambda acc, new: acc+new, nums, 0)
    return ret
