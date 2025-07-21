class Trie:
    def longest_common_prefix(self):
        current_level = self.root
        prefixx = ""
        while True:
            keys = list(current_level.keys())
            if self.end_symbol in keys:
                break
            if len(keys) == 1:
                prefixx += str(keys[0])
                current_level = current_level[keys[0]]
            else:
                break
        return prefixx

    # don't touch below this line

    def __init__(self):
        self.root = {}
        self.end_symbol = "*"

    def add(self, word):
        current = self.root
        for letter in word:
            if letter not in current:
                current[letter] = {}
            current = current[letter]
        current[self.end_symbol] = True
