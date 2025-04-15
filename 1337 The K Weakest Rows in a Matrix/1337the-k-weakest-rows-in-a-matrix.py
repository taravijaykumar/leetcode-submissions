class Solution:
    def kWeakestRows(self, mat: List[List[int]], k: int) -> List[int]:
        counts = []
        i = 0
        for row in mat:
            soldiers = sum(row)
            counts.append((soldiers, i))
            i += 1
        
        heapq.heapify(counts)
        
        res = []
        for i in range(k):
            res.append(heapq.heappop(counts)[1])   
        return res
    