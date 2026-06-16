class Solution:
    def processStr(self, s: str) -> str:
        res = ""
        for c in s:
            if c.isalpha():
                res += c
            elif c == "#":
                res = res * 2
            elif c == "%":
                res = res[::-1]
            else:
                if res:
                    res = res[:len(res)-1]
        return res
