class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # if len(stones) == 1:
        #     return stones[0]
        # if len(stones) == 2:
        #     return abs(stones[1] - stones[0])
        
        max_heap = [-s for s in stones]
        heapq.heapify(max_heap)
        
        while len(max_heap) > 1:
            stone1 = -heapq.heappop(max_heap)
            stone2 = -heapq.heappop(max_heap)
            
            diff = abs(stone2 - stone1)
            
            if diff > 0:
                heapq.heappush(max_heap, -diff)
        
        if len(max_heap) == 0:
            return 0

        return -max_heap[0]
        