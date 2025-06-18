import functools


def factorial_r(x):
    return functools.reduce(lambda acc, new: acc*new, range(1, x+1), 1)
    # if x:
    #     return x * factorial_r(x-1)
    # else:
    #     return 1
