class HashMap:
    def key_to_index(self, key: str):
        sum = 0
        for ch in key:
            sum += ord(ch)
        return sum % len(self.hashmap)

    # don't touch below this line

    def __init__(self, size):
        self.hashmap = [None for i in range(size)]

    def __repr__(self):
        buckets = []
        for v in self.hashmap:
            if v is not None:
                buckets.append(v)
        return str(buckets)
