class HashMap:
    def insert(self, key, value):
        original_index = self.key_to_index(key)
        first_iteration = True
        index = original_index
        underlying = len(self.hashmap)
        while self.hashmap[index] is not None and key != self.hashmap[index][0]:
            if not first_iteration and index == original_index:
                raise Exception("hashmap is full")
            index += 1
            if index >= underlying:
                index = 0
            first_iteration = False
        self.hashmap[index] = (key, value)
        print(self.hashmap)

    def get(self, key):
        original_index = self.key_to_index(key)
        first_iteration = True
        index = original_index
        underlying = len(self.hashmap)

        while self.hashmap[index] is not None:
            key_cur = self.hashmap[index][0]
            val_cur = self.hashmap[index][1]
            if key == key_cur:
                return val_cur
            if not first_iteration and index == original_index:
                raise Exception("sorry, key not found")
            if key != key_cur:
                index += 1
                if index >= underlying:
                    index = 0
            first_iteration = False
        raise Exception("sorry, key not found")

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
