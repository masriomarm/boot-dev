valid_formats = [
    "docx",
    "pdf",
    "txt",
    "pptx",
    "ppt",
    "md",
]

# Don't edit above this line


def pair_document_with_format(doc_names, doc_formats):
    zipped = zip(doc_names, doc_formats)
    filtered = filter(
        lambda zipped_item: zipped_item[1] in valid_formats, zipped)
    ret = list(filtered)

    return ret
