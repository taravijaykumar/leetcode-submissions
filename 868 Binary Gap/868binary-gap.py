class Solution:
    def binaryGap(self, n: int) -> int:
        binary = bin(n)[2:]

        prev = None
        dist = 0

        for i, b in enumerate(binary):
            if b == "1":
                if prev is not None:
                    dist = max(dist, i - prev)
                prev = i
        
        return dist
