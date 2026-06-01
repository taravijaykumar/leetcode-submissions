class Solution:
    def asteroidsDestroyed(self, mass: int, asteroids: List[int]) -> bool:
        import heapq
        heap = []
        for a in asteroids:
            heapq.heappush(heap, a)

        while heap:
            if mass >= heap[0]:
                m = heapq.heappop(heap)
                mass += m
            else:
                return False
        
        return True