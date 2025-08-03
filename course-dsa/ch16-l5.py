def tsp(cities, paths, dist):
    routes = sorted(permutations(cities))

    for route in routes:
        # print(route)
        distance = 0
        for city in range(1, len(cities)):
            path = paths[route[city - 2]][route[city - 1]]
            # print(path)
            distance += path
        if distance < dist:
            return True
    return False


# don't touch below this line


def permutations(arr):
    res = []
    res = helper(res, arr, len(arr))
    return res


def helper(res, arr, n):
    if n == 1:
        tmp = arr.copy()
        res.append(tmp)
    else:
        for i in range(n):
            res = helper(res, arr, n - 1)
            if n % 2 == 1:
                arr[n - 1], arr[i] = arr[i], arr[n - 1]
            else:
                arr[0], arr[n - 1] = arr[n - 1], arr[0]
    return res


# def main():
#     paths = [
#         [0, 988, 523, 497],
#         [988, 0, 850, 940],
#         [523, 850, 0, 802],
#         [497, 940, 802, 0],
#     ]
#     cities = [1, 2, 3, 4]

#     print(tsp(cities, paths, 1877))


# main()
