class Trie:
    def search_level(self, current_level: dict, current_prefix, words):
        if current_level.get(self.end_symbol):
            words.append(current_prefix)

        for key, val in sorted(current_level.items()):
            if key == self.end_symbol:
                continue

            self.search_level(val, current_prefix + key, words)

    def words_with_prefix(self, prefix):
        words = []
        current_level = self.root
        for ch in prefix:
            val = current_level.get(ch)

            if val is None:
                return []

            current_level = current_level[ch]

        self.search_level(current_level, prefix, words)
        return words

    # don't touch below this line

    def __init__(self):
        self.root = {}
        self.end_symbol = "*"

    def add(self, word):
        current_level = self.root
        for letter in word:
            if letter not in current_level:
                current_level[letter] = {}
            current_level = current_level[letter]
        current_level[self.end_symbol] = True
