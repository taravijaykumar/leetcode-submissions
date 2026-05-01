# class Solution:
#     def maxRotateFunction(self, nums: List[int]) -> int:
#         maxf =  -float('inf')
#         for k in range(0, len(nums)):
#             maxf = max(maxf, self.F(k, nums))
#         return maxf
    
#     def F(self, k, nums):
#         f = 0
#         N = len(nums)
#         for i in range(0, len(nums)):
#             f += i * nums[(N - k + i) % N]
#         return f

class Solution:
    def maxRotateFunction(self, nums: List[int]) -> int:
        f, n, numSum = 0, len(nums), sum(nums)
        for i, num in enumerate(nums):
            f += i * num
        res = f
        for i in range(n - 1, 0, -1):
            f = f + numSum - n * nums[i]
            res = max(res, f)
        return res