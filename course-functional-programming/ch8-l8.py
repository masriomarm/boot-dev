def replacer(old, new):
    def replacer_replace(decorated_func):
        def wrapper(input_str: str):
            replaced = input_str.replace(old, new)
            processed = decorated_func(replaced)
            return processed
            pass
        return wrapper
    return replacer_replace


@replacer('&', "&amp;")
# ?
@replacer('<', "&lt;")
# ?
@replacer('>', "&gt;")
# ?
@replacer('"', "&quot;")
# ?
@replacer('\'', "&#x27;")
def tag_pre(text):
    return f"<pre>{text}</pre>"
