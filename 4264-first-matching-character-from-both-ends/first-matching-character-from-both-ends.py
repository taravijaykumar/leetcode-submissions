class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        res = -1
        for i in range(len(s)//2+1):
            if s[i] == s[len(s)-i-1]:
                return i
        return res