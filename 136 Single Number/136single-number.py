from collections import defaultdict

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
#         seen = defaultdict(int)
        
#         for num in nums:
#             seen[num] += 1
        
#         for num, count in seen.items():
#             if count == 1:
#                 return num
            
        # return 2 * sum(set(nums)) - sum(nums)
        
        a = 0
        for i in nums:
            a ^= i
        return a
            