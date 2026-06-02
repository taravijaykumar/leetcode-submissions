class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        res = []
        data = defaultdict(int)

        for id, val in nums1:
            data[id] += val
        for id, val in nums2:
            data[id] += val
        
        for id, val in data.items():
            res.append([id,val])
        
        res.sort(key=lambda x: x[0])
        return res