def find_longest_word(document, longest_word=""):
    words = document.split(maxsplit=1)
    if len(words) == 0:
        return ''
    if len(words) == 1:
        if len(words[0]) > len(longest_word):
            return words[0]
        else:
            return longest_word
    else:
        if len(words[0]) > len(longest_word):
            longest_word = words[0]
        return find_longest_word(words[1], longest_word)


def main():
    input = 'Let us cross over the river treeeees and rest under the shade of the trees'

    ret = find_longest_word(input)
    print(ret)


main()
