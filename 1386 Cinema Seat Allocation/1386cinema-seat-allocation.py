from collections import defaultdict

class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: List[List[int]]) -> int:
        '''
        [2,3,4,5]   (left)
        [4,5,6,7]   (middle)
        [6,7,8,9]   (right)
        '''
        rows = defaultdict(set)

        for r, c in reservedSeats:
            rows[r].add(c)

        res = (n - len(rows)) * 2  # rows with no reservations

        for r in rows:
            seats = rows[r]

            left = all(c not in seats for c in [2,3,4,5])
            right = all(c not in seats for c in [6,7,8,9])

            if left:
                res += 1
            if right:
                res += 1

            if not left and not right:
                mid =  all(c not in seats for c in [4,5,6,7])
                if mid:
                    res += 1

        return res