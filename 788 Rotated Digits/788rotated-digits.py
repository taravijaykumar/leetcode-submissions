class Solution:
    def rotatedDigits(self, n: int) -> int:
        cnt = 0
        for i in range(1, n+1):
            if self.isGood(i):
                # print(i)
                cnt += 1
        return cnt
        

    def isGood(self, num):
        flag = False

        while num:
            digit = num % 10
            if digit in {3, 4, 7}:
                return False
            if digit in {2, 5, 6, 9}:
                flag = True
            num = num // 10
        
        return flag