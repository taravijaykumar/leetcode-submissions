class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_1 = max_2  = -float('inf')
        for num in nums:
            if num > max_1:
                max_2 = max_1
                max_1 = num
            elif num > max_2:
                max_2 = num
        return (max_1-1) * (max_2-1)