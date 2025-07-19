class Trie:
    def add(self, word):
        current_level = self.root
        for ch in word:
            val = current_level.get(ch)
            if not val:
                current_level[ch] = {}
            current_level = current_level[ch]
        current_level.update({self.end_symbol: True})

    # don't touch below this line

    def __init__(self):
        self.root = {}
        self.end_symbol = "*"
