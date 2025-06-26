import math


def log_scale(data, base):
    return list(map(lambda num: math.log(num, base), data))
