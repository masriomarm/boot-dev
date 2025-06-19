def word_count_aggregator():
    count = 0

    def word_count(doc):
        nonlocal count
        words = doc.split()
        added = len(words)
        count += added
        return count
    return word_count


def main():
    input = """
        Welcome to the jungle
        We've got fun and games
        We've got everything you want honey
    """
    print(input.split())
    print(word_count_aggregator()(input))


main()
