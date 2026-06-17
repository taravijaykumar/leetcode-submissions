class Solution:
    def processStr(self, s: str, k: int) -> str:
        length = [0] * len(s)
        l = 0

        for i, c in enumerate(s):
            if c.isalpha():
                l += 1
            elif c == "#":
                l = min(l * 2, 10 ** 15)
            elif c == "*":
                if l > 0:
                    l -= 1
            length[i] = l
        
        if k >= l:
            return "."

        for i in range(len(s) - 1, -1, -1):
            c = s[i]

            if c.isalpha():
                if length[i] - 1 == k:
                    return c
            elif c == "#":
                prev = length[i] // 2
                if k >= prev:
                    k -= prev
            elif c == "%":
                k = length[i] - 1 - k
            
        return "."
        

        print(length)
            
        # res = ""
        # for i, c in enumerate(s):
        #     if c.isalpha():
        #         res += c
        #     elif c == "#":
        #         res = res * 2
        #     elif c == "%":
        #         res = res[::-1]
        #     else:
        #         if res:
        #             res = res[:len(res)-1]
        # if k < len(res):
        #     return res[k]

        # return "."
