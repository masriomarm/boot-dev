class HashMap:
    def insert(self, key, value):
        self.resize()
        index = self.key_to_index(key)
        self.hashmap[index] = (key, value)

    def resize(self):
        # If the length of the underlying hashmap is 0, make the length 1 (by just adding a None entry).
        underlying = len(self.hashmap)
        if not underlying:
            self.hashmap = [None]
        # Get the current load. If it's less than 5%, do nothing, we have plenty of space
        load = self.current_load()
        # Otherwise, store the current hashmap in a temporary variable, create a new empty hashmap that's 10x the size of the current one, and add all the key-value pairs from the temporary variable into the new hashmap.
        if load < 0.05:
            return
        else:
            curr_hashmap = self.hashmap
            new_hashmap = [None for i in range(underlying * 10)]
            self.hashmap = new_hashmap
            for rec in curr_hashmap:
                if rec is None:
                    continue
                self.insert(*rec)

    def current_load(self):
        # It returns the number of filled buckets in the hashmap as a ratio of the total number of buckets (In a hashmap, a bucket is simply a slot that stores one or more key-value pairs).
        underlying = len(self.hashmap)
        ret = 1
        if underlying:
            filled = len(list(filter(lambda buc: buc is not None, self.hashmap)))
            ret = filled / underlying

        return ret

    # don't touch below this line

    def __init__(self, size):
        self.hashmap = [None for i in range(size)]

    def key_to_index(self, key):
        sum = 0
        for c in key:
            sum += ord(c)
        return sum % len(self.hashmap)

    def __repr__(self):
        final = ""
        for i, v in enumerate(self.hashmap):
            if v != None:
                final += f" - {str(v)}\n"
        return final
