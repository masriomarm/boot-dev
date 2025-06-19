def converted_font_size(font_size):
    def doc_scaler(doc_type):
        scale = 0
        if doc_type == "txt":
            scale = 1
        if doc_type == "md":
            scale = 2
        if doc_type == "docx":
            scale = 3
        if scale:
            return font_size * scale
        raise ValueError("invalid doc type")

    return doc_scaler
