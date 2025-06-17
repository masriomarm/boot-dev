def remove_invalid_lines(document):
    lines = document.split('\n')
    filtered = filter(filter_fun, lines)
    ret = '\n'.join(filtered)
    return ret


def filter_fun(line):
    return (not line.startswith('-'))
