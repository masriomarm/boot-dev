def lines_with_sequence(char):
    def with_char(length):
        def with_lenth(doc):
            sequence = char * length
            words = doc.split()
            filtered = list(filter(lambda word: sequence in word, words))
            ret = len(filtered)
            return ret
        return with_lenth
    return with_char
