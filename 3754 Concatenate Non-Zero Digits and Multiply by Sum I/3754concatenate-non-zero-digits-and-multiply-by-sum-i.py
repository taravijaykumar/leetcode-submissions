class Solution:
    def sumAndMultiply(self, n: int) -> int:
        sumx = 0
        x = 0
        mult = 1

        while n:
            digit = n % 10
            if digit != 0:
                sumx += digit
                x = x + mult * digit
                mult = mult * 10
            n = n // 10

        return x * sumx