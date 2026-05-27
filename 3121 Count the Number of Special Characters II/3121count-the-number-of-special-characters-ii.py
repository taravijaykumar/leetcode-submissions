class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        count = 0
        lower = {}
        upper = {}

        for i, c in enumerate(word):
            if c.islower():
                lower[c] = i 
            if c.isupper() and c not in upper:
                upper[c] = i
            
        count = 0
        for c in lower:
            cu = c.upper()
            if cu in upper and upper[cu] > lower[c]:
                count += 1
        
        return count