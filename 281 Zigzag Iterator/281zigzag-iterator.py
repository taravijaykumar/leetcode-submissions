from collections import deque

class ZigzagIterator:
    def __init__(self, v1, v2):
        self.queue = deque()

        if v1:
            self.queue.append((v1, 0))
        if v2:
            self.queue.append((v2, 0))

    def next(self):
        vec, idx = self.queue.popleft()
        val = vec[idx]

        if idx + 1 < len(vec):
            self.queue.append((vec, idx + 1))

        return val

    def hasNext(self):
        return len(self.queue) > 0