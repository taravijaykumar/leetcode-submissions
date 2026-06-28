class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counts = Counter(nums)

        heaps = [(-count, num) for num, count in counts.items()] 
        heapify(heaps)

        res = []
        for i in range(k):
            res.append(heappop(heaps)[1])
        
        return res

        