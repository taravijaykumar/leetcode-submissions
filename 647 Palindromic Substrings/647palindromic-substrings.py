class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        total = 0

        def expand(l, r):
            nonlocal total
            while l >= 0 and r < n and s[l] == s[r]:
                total += 1
                l -= 1
                r += 1

        for i in range(n):
            expand(i, i)     # odd-length palindromes
            expand(i, i + 1) # even-length palindromes

        return total
