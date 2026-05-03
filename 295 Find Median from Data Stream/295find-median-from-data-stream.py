import heapq

class MedianFinder:
    def __init__(self):
        self.left = []   # max heap (store negatives)
        self.right = []  # min heap

    def addNum(self, num: int) -> None:
        # step 1: push to left (max heap)
        heapq.heappush(self.left, -num)

        # step 2: move largest from left → right
        heapq.heappush(self.right, -heapq.heappop(self.left))

        # step 3: rebalance (left can have 1 extra)
        if len(self.right) > len(self.left):
            heapq.heappush(self.left, -heapq.heappop(self.right))

    def findMedian(self) -> float:
        if len(self.left) > len(self.right):
            return -self.left[0]
        return (-self.left[0] + self.right[0]) / 2