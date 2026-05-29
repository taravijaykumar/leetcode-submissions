class Solution:
    def minElement(self, nums: List[int]) -> int:
        def sum(num):
            sum = 0
            while num:
                sum += num % 10
                num = num // 10
            return sum
        
        min_sum = float('inf')
        for num in nums:
            min_sum = min(min_sum, sum(num))
        
        return min_sum