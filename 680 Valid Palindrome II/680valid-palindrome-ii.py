class Solution:
    def validPalindrome(self, s: str) -> bool:
        # {a:2, b:1}
        i = 0
        j = len(s)-1
        while i < j:
            if s[i] != s[j]:
                return self.is_palindrome(s, i, j - 1) or self.is_palindrome(s, i + 1, j)
            i+=1
            j-=1
        return True
        
        
    
    def is_palindrome(self, s, i, j):
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True