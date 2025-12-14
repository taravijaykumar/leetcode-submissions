class Solution:
    def firstCompleteIndex(self, arr: List[int], mat: List[List[int]]) -> int:
        positions = {}
        row_freq = defaultdict(int)
        col_freq = defaultdict(int)

        m, n = len(mat), len(mat[0])

        for row in range(m):
            for col in range(n):
                positions[mat[row][col]] = (row, col)


        count = 0
        for val in arr:
            row, col = positions[val]
            row_freq[row] += 1
            col_freq[col] += 1

            if row_freq[row] == n or col_freq[col] == m:
                return count
            count += 1

        return count

        '''
        4 3 5
        1 2 6 
        '''


        