class Trie:
    def exists(self, word):
        current = self.root
        for ch in word:
            val = current.get(ch)
            if not val:
                return False
            current = current[ch]

        if current.get(self.end_symbol):
            return True
        else:
            return False

    # don't touch below this line

    def add(self, word):
        current = self.root
        for letter in word:
            if letter not in current:
                current[letter] = {}
            current = current[letter]
        current[self.end_symbol] = True

    def __init__(self):
        self.root = {}
        self.end_symbol = "*"
