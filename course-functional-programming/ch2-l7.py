import functools


def join(doc_so_far: str, sentence: str):
    if not doc_so_far.endswith('.'):
        doc_so_far += '.'
    doc_so_far += ' ' + sentence
    doc_so_far += '.'
    return doc_so_far


def join_first_sentences(sentences, n):
    ret = ""
    if n:
        ret = functools.reduce(join, sentences[:n])
    return ret
