class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        max_heap = []
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                val = matrix[i][j]
                heapq.heappush(max_heap, -val)
               
                if len(max_heap) > k:
                    heapq.heappop(max_heap) 
        
        return -heapq.heappop(max_heap)
                