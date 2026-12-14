class Solution:
    def findGCD(self, nums: list[int]) -> int:
        mn = min(nums)
        mx = max(nums)
        
        gcd = 1

        for i in range(1, mn+1):
            if mx % i == 0 and mn % i == 0:
                gcd = i
        
        return gcd