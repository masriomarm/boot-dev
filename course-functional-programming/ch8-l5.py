from functools import lru_cache


@lru_cache
def is_palindrome(word):
    if len(word) == 1 or len(word) == 0:
        return True
    if not word[0] == word[-1]:
        return False

    return is_palindrome(word[1:-1])
    pass


def main():
    input = 'aibohphobia'
    ret = is_palindrome(input)
    print(ret)

    input = ''
    ret = is_palindrome(input)
    print(ret)


main()
