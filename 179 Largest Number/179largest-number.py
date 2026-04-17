class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        strs = [str(num) for num in nums]

        strs.sort(key=lambda x: x*10, reverse=True)
        print(strs)
        if strs[0] == "0":
            return "0"

        return "".join(strs)