def convert_case(text, target_format):
    if not text or not target_format:
        raise ValueError(f"no text or target format provided")

    ret = None
    if target_format == "uppercase":
        ret = text.upper()
    if target_format == "lowercase":
        ret = text.lower()
    if target_format == "titlecase":
        ret = text.title()

    if ret:
        return ret
    else:
        raise ValueError(f"unsupported format: {target_format}")
