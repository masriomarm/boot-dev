def fib(n):
    grandparent = 0
    parent = 1
    current = 1
    if not n:
        current = 0
    for idx in range(0, n-1):
        current = parent + grandparent
        grandparent = parent
        parent = current
    return current
