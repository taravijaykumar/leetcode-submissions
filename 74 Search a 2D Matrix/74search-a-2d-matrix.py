class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        row, col = m-1, 0

        while 0<=row<m and 0<=col<n:
            if matrix[row][col] == target:
                return True
            if matrix[row][col] > target:
                row = row - 1
            else:
                col = col + 1
        return False