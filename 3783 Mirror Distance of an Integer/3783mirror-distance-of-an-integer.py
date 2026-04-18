class Solution:
    def mirrorDistance(self, n: int) -> int:
        def reverse(num):
            res = 0
            while num:
                res = res*10 + num%10
                num = num // 10
            return res
        
        return abs(n - reverse(n))