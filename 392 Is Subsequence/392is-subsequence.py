class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        s1 = t1 = 0
        count = 0

        if len(s) > len(t):
            return False
        
        while s1 < len(s) and t1 < len(t):
            if s[s1] == t[t1]:
                count += 1
                s1 += 1
                t1 += 1
            else:
                t1 += 1
        return count == len(s)