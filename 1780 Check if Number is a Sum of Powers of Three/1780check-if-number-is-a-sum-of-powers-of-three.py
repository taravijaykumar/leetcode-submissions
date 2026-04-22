class Solution:
    def checkPowersOfThree(self, n: int) -> bool:
        p = 16

        while n > 0 and p >= 0:
            while 3 ** p > n:
                p -= 1
            n = n - 3**p
            p -= 1

        return True if n == 0 else False