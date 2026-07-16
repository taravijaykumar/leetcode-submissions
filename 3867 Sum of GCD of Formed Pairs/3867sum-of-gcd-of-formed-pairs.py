class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        def gcd(a,b):
            while b:
                a,b = b, a % b
            return abs(a)

        mx = [nums[0]]

        for i in range(1, len(nums)):
            mx.append(max(mx[-1], nums[i]))
        
        prefixGcd = [nums[0]]
        for i in range(1, len(nums)):
            prefixGcd.append(gcd(nums[i], mx[i]))
        
        prefixGcd.sort()

        left, right = 0, len(nums) - 1
        sum_gcd = 0
        while left < right:
            sum_gcd += gcd(prefixGcd[left], prefixGcd[right])
            left += 1
            right -=1 

        return sum_gcd