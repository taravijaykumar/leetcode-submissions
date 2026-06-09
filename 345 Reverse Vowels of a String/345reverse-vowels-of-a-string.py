class Solution:
    def reverseVowels(self, s: str) -> str:
        
        left, right = 0, len(s) - 1
        vowel = {"a", "e", "i", "o", "u", "A", "E", "I", "O","U"}
        s = list(s)

        while left < right:
            while 0 <= left < len(s) and s[left] not in vowel:
                left += 1
            while 0 <= right < len(s) and s[right] not in vowel:
                right -= 1
                
            if left < right:
                s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
        
        return "".join(s)