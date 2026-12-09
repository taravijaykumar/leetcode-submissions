from collections import defaultdict
import bisect

class TimeMap:

    def __init__(self):
        self.cache = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.cache[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.cache:
            return ""

        arr = self.cache[key]
        i = bisect.bisect_right(arr, (timestamp, chr(255)))

        if i == 0:
            return ""
        return arr[i-1][1]