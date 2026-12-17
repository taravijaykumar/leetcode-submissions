from heapq import heappush, heappop

class StockPrice:

    def __init__(self):
        self.min = []
        self.max = []
        self.prices = {}
        self.latest = 0

    def update(self, timestamp: int, price: int) -> None:
        self.prices[timestamp] = price
        self.latest = max(self.latest, timestamp)

        heappush(self.min, (price, timestamp))
        heappush(self.max, (-price, timestamp))

    def current(self) -> int:
        return self.prices[self.latest]

    def maximum(self) -> int:
        while self.max:
            p, t = self.max[0]

            if -p == self.prices[t]:
                return -p

            heappop(self.max)

    def minimum(self) -> int:
        while self.min:
            p, t = self.min[0]

            if p == self.prices[t]:
                return p

            heappop(self.min)