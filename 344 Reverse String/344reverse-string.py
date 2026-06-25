class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        def rec(i, j):
            # print(i, j, s)
            if not 0 <= i < len(s) or not 0 <= j < len(s) or not i <= j:
                return
            s[i], s[j] = s[j], s[i]
            rec(i + 1, j - 1)
        rec(0,len(s)-1)