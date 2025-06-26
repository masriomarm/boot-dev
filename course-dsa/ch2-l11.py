import functools


def num_possible_orders(num_posts):
    ret = functools.reduce(lambda acc, new: acc*new, range(1, num_posts+1), 1)
    return ret
