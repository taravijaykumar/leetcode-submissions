class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {"a","e","i","o","u"}
        v = 0
        max_v = 0
        
        for end in range(len(s)):
            if s[end] in vowels:
                v += 1
            if end >= k and s[end-k] in vowels:
                v -= 1
            max_v = max(max_v, v)
        return max_v
            