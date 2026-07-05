class Solution:
    def hammingWeight(self, n: int) -> int:
        total = 0
        for c in bin(n)[2:]:
            if c == "1":
                total += 1
        return total