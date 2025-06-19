def doc_format_checker_and_converter(conversion_function, valid_formats):
    def ret_function(filename, content):
        extenstion = filename.split('.')
        if extenstion.pop() in valid_formats:
            return conversion_function(content)
        else:
            raise ValueError("invalid file format")
    return ret_function


# Don't edit below this line


def capitalize_content(content):
    return content.upper()


def reverse_content(content):
    return content[::-1]
