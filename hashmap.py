class HashMapEntry:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.tombstone = False


class HashMap:
    """
    Simple open-addressing hash map with linear probing.
    Keys: integers (song_id). Values: arbitrary (Song objects).
    """

    def __init__(self, initial_capacity=16, load_factor=0.6):

        self.capacity = max(2, initial_capacity)
        self.size = 0
        self.load_factor = load_factor
        self.table = [None] * self.capacity

    def _hash(self, key):
        # simple integer mixing
        h = key
        h ^= (h >> 16)
        return h & 0x7FFFFFFF

    def _resize(self):
        old_table = self.table
        self.capacity *= 2
        self.table = [None] * self.capacity
        self.size = 0
        for e in old_table:
            if e is not None and not e.tombstone:
                self.put(e.key, e.value)

    def put(self, key, value):
        if self.size + 1 > int(self.capacity * self.load_factor):
            self._resize()

        idx = self._hash(key) % self.capacity
        first_tombstone = -1

        while True:
            e = self.table[idx]
            if e is None:
                if first_tombstone != -1:
                    idx = first_tombstone
                self.table[idx] = HashMapEntry(key, value)
                self.size += 1
                return True
            elif e.tombstone:
                if first_tombstone == -1:
                    first_tombstone = idx
            elif e.key == key:
                # replace
                self.table[idx].value = value
                return True
            idx = (idx + 1) % self.capacity

    def get(self, key):
        idx = self._hash(key) % self.capacity
        start = idx
        while True:
            e = self.table[idx]
            if e is None:
                return None
            if not e.tombstone and e.key == key:
                return e.value
            idx = (idx + 1) % self.capacity
            if idx == start:
                return None

    def contains(self, key):
        return self.get(key) is not None

    def remove(self, key):
        idx = self._hash(key) % self.capacity
        start = idx
        while True:
            e = self.table[idx]
            if e is None:
                return False
            if not e.tombstone and e.key == key:
                e.tombstone = True
                e.value = None
                self.size -= 1
                return True
            idx = (idx + 1) % self.capacity
            if idx == start:
                return False

    def items(self):
        # return list of (key, value) pairs
        res = []
        for e in self.table:
            if e is not None and not e.tombstone:
                res.append((e.key, e.value))
        return res

    def values(self):
        res = []
        for e in self.table:
            if e is not None and not e.tombstone:
                res.append(e.value)
        return res

    def keys(self):
        res = []
        for e in self.table:
            if e is not None and not e.tombstone:
                res.append(e.key)
        return res

    def clear(self):
        self.table = [None] * self.capacity
        self.size = 0