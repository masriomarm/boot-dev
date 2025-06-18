def word_count_memo(document: str, memos: dict):
    cached = memos.copy()
    count = cached.get(document, word_count(document))
    cached[document] = count

    return count, cached


# Don't edit below this line


def word_count(document):
    count = len(document.split())
    return count
