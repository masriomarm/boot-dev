from stack import Stack


def is_balanced(input_str):
    pairs = {
        '(': ')',
        '[': ']',
        '{': '}',
    }
    opener = []
    closer = []
    for key, val in pairs.items():
        opener.append(key)
        closer.append(val)

    found = Stack()
    for ch in input_str:
        if ch in opener:
            found.push(ch)
        if ch in closer:
            ch_closer = pairs.get(found.pop())
            if not ch_closer or not ch == ch_closer:
                return False

    return found.size() == 0
