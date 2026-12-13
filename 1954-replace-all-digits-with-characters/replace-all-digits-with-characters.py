class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        for c in s:
            if c.isdigit():
                temp = chr(ord(res[-1]) + int(c))
                res.append(temp)
            else:
                res.append(c)
        return ''.join(res)