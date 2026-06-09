class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # # 1 2 3 4 5 
        # m = len(nums1)
        # n = len(nums2)

        # p1 = p2 = 0
        # res = []

        # while p1 < m and p2 < n:
        #     if nums1[p1] < nums2[p2]:
        #         res.append(nums1[p1])
        #         p1 += 1
        #     else:
        #         res.append(nums2[p2])
        #         p2 += 1
        # while p1 < m:
        #     res.append(nums1[p1])
        #     p1 += 1
        # while p2 < n:
        #     res.append(nums2[p2])
        #     p2 += 1
        
        # i = m + n

        # print(res)
        # if i % 2 == 0:
        #     return (res[i//2 - 1] + res[i//2]) / 2
        # else:
        #     return res[i//2]
        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A
        
        m, n = len(A), len(B)
        low, high = 0, m

        while low <= high:
            i = (low + high) // 2
            j = (m + n + 1) // 2 - i

            # A: [ ... Aleft | Aright ... ]
            # B: [ ... Bleft | Bright ... ]

            Aleft = A[i-1] if i > 0 else float('-inf')
            Aright = A[i] if i < m else float('inf')
            Bleft = B[j-1] if j > 0 else float('-inf')
            Bright = B[j] if j < n else float('inf')

            if Aleft <= Bright and Bleft <= Aright:
                # max(left side) <= min(right side)
                if (m + n) % 2 == 0:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
                else:
                    return max(Aleft, Bleft)

            elif Aleft > Bright:
                high = i - 1
            else:
                low = i + 1



