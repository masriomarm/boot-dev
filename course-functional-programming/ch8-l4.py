def markdown_to_text_decorator(func):
    def wrapper(*args, **kwargs):
        new_list = map(convert_md_to_txt, args)
        new_dict = {}
        for key, val in kwargs.items():
            new_dict[key] = convert_md_to_txt(val)

        return func(*new_list, **new_dict)

    return wrapper


# don't touch below this line


def convert_md_to_txt(doc):
    lines = doc.split("\n")
    for i in range(len(lines)):
        line = lines[i]
        lines[i] = line.lstrip("# ")
    return "\n".join(lines)
