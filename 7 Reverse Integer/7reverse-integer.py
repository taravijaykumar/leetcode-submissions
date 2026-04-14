class Solution:
    def reverse(self, x: int) -> int:
        MIN_INT = -2**31
        MAX_INT = 2**31 -1
 
        sign = -1 if x < 0 else 1

        num = 0
        x = abs(x)

        while x:
            digit = x % 10
            num = 10*num + digit
            x = x // 10
            # print(num)

            if num < MIN_INT or num > MAX_INT:
                return 0

        return sign * num