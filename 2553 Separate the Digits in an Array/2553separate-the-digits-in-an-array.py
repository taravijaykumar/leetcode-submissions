class Solution:
    # def separateDigits(self, nums: List[int]) -> List[int]:
    #     res = []
    #     for num in nums:
    #         n = list(str(num))
    #         res.extend([int(i) for i in n])
    #     return res
    def separateDigits(self, nums: List[int]) -> List[int]:
        res = []
        for x in nums:
            tmp = []
            while x > 0:
                tmp.append(x % 10)
                x //= 10
            res.extend(tmp[::-1])
        return res