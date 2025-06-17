def add_format(default_formats, new_format):
    ret = default_formats.copy()
    ret[new_format] = True
    return ret


def remove_format(default_formats, old_format):
    ret = default_formats.copy()
    ret[old_format] = False
    return ret
