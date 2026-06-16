class DequeArray:
    """
    Circular buffer deque implementation with append, pop, remove_by_id and iteration.
    Stores Song objects (which have .id).
    """
    def __init__(self, initial_capacity=8):
        self.capacity = max(2, initial_capacity)
        self.buffer = [None] * self.capacity
        self.head = 0  # index of first element
        self.tail = 0  # index of next insertion at end
        self.count = 0

    def __len__(self):
        return self.count

    def _resize(self):
        new_cap = self.capacity * 2
        new_buf = [None] * new_cap
        for i in range(self.count):
            new_buf[i] = self.buffer[(self.head + i) % self.capacity]
        self.buffer = new_buf
        self.capacity = new_cap
        self.head = 0
        self.tail = self.count

    def append(self, value):
        if self.count == self.capacity:
            self._resize()
        self.buffer[self.tail] = value
        self.tail = (self.tail + 1) % self.capacity
        self.count += 1

    def pop(self):
        if self.count == 0:
            raise IndexError("pop from empty deque")
        # pop from end
        self.tail = (self.tail - 1 + self.capacity) % self.capacity
        val = self.buffer[self.tail]
        self.buffer[self.tail] = None
        self.count -= 1
        return val

    def peek_last(self):
        if self.count == 0:
            return None
        idx = (self.tail - 1 + self.capacity) % self.capacity
        return self.buffer[idx]

    def to_list(self):
        # utility to build a Python list snapshot (used sparingly)
        out = []
        for i in range(self.count):
            out.append(self.buffer[(self.head + i) % self.capacity])
        return out

    def remove_by_id(self, song_id):
        # remove all entries with song.id == song_id
        if self.count == 0:
            return
        new_buf = [None] * self.capacity
        new_count = 0
        for i in range(self.count):
            v = self.buffer[(self.head + i) % self.capacity]
            if v is not None and getattr(v, "id", None) == song_id:
                continue
            new_buf[new_count] = v
            new_count += 1
        self.buffer = new_buf
        self.count = new_count
        self.head = 0
        self.tail = new_count % self.capacity