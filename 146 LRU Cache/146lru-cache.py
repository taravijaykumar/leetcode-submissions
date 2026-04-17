class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key in self.cache:
            self.cache.move_to_end(key, last=False)
            return self.cache[key]
        return -1
    
    def put(self, key: int, value: int) -> None:
        if len(self.cache) == self.capacity and key not in self.cache:
            self._evict()

        self.cache[key] = value
        self.cache.move_to_end(key, last=False)
            
    def _evict(self):
        if self.cache:
            self.cache.popitem(last=True)
