def add_prefix(document, documents):
    prefix = f"{len(documents)}. "
    new_doc = prefix + document
    new_doc = (new_doc,)
    documents = documents + new_doc
    return documents
