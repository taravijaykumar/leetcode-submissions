class Solution:
    def maxProduct(self, n: int) -> int:
        max_1, max_2 = 0, 0

        while n > 0:
            val = n % 10
            if val > max_1:
                max_2 = max_1
                max_1 = val
            elif val > max_2:
                max_2 = val
            n = n // 10
        
        return max_1 * max_2