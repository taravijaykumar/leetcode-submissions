class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        maxn = max(nums)
        minn = min(nums)

        ns = set(nums)
        res = []
        for i in range(minn, maxn):
            if i not in ns:
                res.append(i)
        return res