from collections import defaultdict
from typing import List

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        pc = Counter(p)
        sc = Counter()
        if len(s) < len(p):
            return []
        
        res = []

        for i in range(len(s)):
            # add new char to window
            sc[s[i]] += 1

            # remove char if window too big
            if i >= len(p):
                if sc[s[i - len(p)]] == 1:
                    del sc[s[i - len(p)]]
                else:
                    sc[s[i - len(p)]] -= 1

            # check match when window size == len(p)
            if pc == sc:
                res.append(i - len(p) + 1)
        
        return res