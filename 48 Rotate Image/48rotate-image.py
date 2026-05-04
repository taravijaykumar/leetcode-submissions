class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        
        0,0 ....... 0,n
        ...         ...
        n,0         n,n
        
           1,1..1,n-1
           
           n-1,1..n-1,n-1
           
           0,0 = N,0
           0,1 = N-1,0
           0,2 = N-2,0
           ...
           0,N = 0,0
           1,N = 1,0
           2,N = 2,0
           ...
           N,N = 0,N
           N-1,N = 1,N
           N-2,N = 2,N
           ...
           N,0 = N,N
           N-1,0 = N,N-1
           N-2,0 = N, N-2
           ...
           0,0 = N,0
           
        
        """

        # n = len(matrix[0])
        # for i in range(n // 2 + n % 2):
        #     for j in range(n // 2):
        #         tmp = matrix[n - 1 - j][i]
        #         matrix[n - 1 - j][i] = matrix[n - 1 - i][n - j - 1]
        #         matrix[n - 1 - i][n - j - 1] = matrix[j][n - 1 - i]
        #         matrix[j][n - 1 - i] = matrix[i][j]
        #         matrix[i][j] = tmp
        
        # for row in matrix:
        #     print(row)
        matrix.reverse()
        # for row in matrix:
        #     print(row)
        # print(matrix)
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]