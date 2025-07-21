class Trie:
    def find_matches(self, document):
        matches = set()
        for char_index in range(len(document)):
            current_level = self.root
            for inner_index in range(len(document[char_index:])):
                offset = char_index + inner_index
                ch = document[offset]
                if ch not in current_level:
                    break
                current_level = current_level[ch]
                if self.end_symbol in current_level:
                    matches.add(document[char_index : offset + 1])
        return matches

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
