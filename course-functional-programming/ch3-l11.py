def remove_emphasis_from_word(word: str):
    target = word
    # strip should remove surround chars.
    stripped = target.strip('*')
    # This removes all chars not surronding only.
    # filtered = filter(lambda ch: not ch == '*', target)
    # ret = ''.join(list(filtered))
    ret = stripped
    return ret


def remove_emphasis_from_line(line):
    words = line.split(' ')
    mapped = map(remove_emphasis_from_word, words)
    ret = ' '.join(list(mapped))
    return ret


def remove_emphasis(doc_content):
    lines = doc_content.split('\n')
    mapped = map(remove_emphasis_from_line, lines)
    ret = '\n'.join(list(mapped))
    return ret


def main():
    word = "**test**"
    doc = """I *love* markdown.
I **really love** markdown.
I ***really really love*** markdown"""
    print(remove_emphasis(doc))


main()
