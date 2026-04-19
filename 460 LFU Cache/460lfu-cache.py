from collections import defaultdict, OrderedDict

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.minFreq = 0

        self.keyToValFreq = {} # { k1: (v1, f1), k2: (v2, f2), ...}
        self.freqToKeys = defaultdict(OrderedDict) # { f1: {k1: v1, k2: v2...} , f2...}       

    def get(self, key: int) -> int:
        if key not in self.keyToValFreq:
            return -1

        value, freq = self.keyToValFreq[key]

        # remove from old frequency list
        del self.freqToKeys[freq][key]

        # update minFreq if needed
        if not self.freqToKeys[freq]:
            del self.freqToKeys[freq]
            if self.minFreq == freq:
                self.minFreq += 1

        # add to new frequency list
        freq += 1
        self.freqToKeys[freq][key] = value
        self.keyToValFreq[key] = (value, freq)

        return value

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        if key in self.keyToValFreq:
            self.keyToValFreq[key] = (value, self.keyToValFreq[key][1])
            self.get(key)  # reuse frequency update
            return

        # evict if needed
        if self.size == self.capacity:
            evict_key, _ = self.freqToKeys[self.minFreq].popitem(last=False)
            del self.keyToValFreq[evict_key]
            self.size -= 1

        # insert new key
        self.keyToValFreq[key] = (value, 1)
        self.freqToKeys[1][key] = value
        self.minFreq = 1
        self.size += 1