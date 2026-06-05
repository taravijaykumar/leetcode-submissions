from heapq import heappush, heappop

class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        jobs = sorted(zip(startTime, endTime, profit))
        maxprofit = 0
        heap = []
        
        for start, end, profit in jobs:
            while heap and start >= heap[0][0]:
                maxprofit = max(maxprofit, heap[0][1])
                heappop(heap)
            
            combined_job = (end, profit + maxprofit)
            
            heappush(heap, combined_job)
            
        while heap:
            maxprofit = max(maxprofit, heap[0][1])
            heappop(heap)
        
        return maxprofit

'''
class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        # time: O(nlogn) & space: O(n)
        intervals = [(startTime[i], endTime[i], profit[i]) for i in range(len(startTime))]
        intervals.sort(key=lambda x: x[1])
        
        dp = [[0,0]]
        
        for s,e,p in intervals:
            idx = bisect.bisect_left(dp, [s+1]) - 1
            
            # profit increase from previous profit
            if p+dp[idx][1] > dp[-1][1]:
                dp.append([e, p+dp[idx][1]])
                
        return dp[-1][1]
    
    def bisect_left(self, arr, target):
        # O(logn)
        # use binary search to find largest index of 1st tuple element smaller than target 
        start, end = 0, len(arr)
        while start < end:
            mid = (start+end)//2
            
            if target < arr[mid][0]:
                end = mid
            else:
                start = mid+1
                
        return start-1
'''