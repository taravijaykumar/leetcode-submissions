class Solution:
    def connectSticks(self, sticks: List[int]) -> int:
        min_heap = []
        cost = 0
        
        for stick in sticks:
            heapq.heappush(min_heap, stick)
            
        while len(min_heap) > 1:
            stick1 = heapq.heappop(min_heap)
            stick2 = heapq.heappop(min_heap)
            
            cost += (stick2 + stick1)
            
            heapq.heappush(min_heap, stick1+stick2)
        
        return cost