class Solution:
    def findDiagonalOrder(self, matrix: List[List[int]]) -> List[int]:
        '''
        Input: mat = [[1,2,3],[4,5,6],[7,8,9]]
        Output: [1,2,4,7,5,3,6,8,9]
        
        (0,0)    (0,1) (1,0)    (2,0) (1,1) (0,2) (1,2)    (2,1) (2,2)
        0         1     1          2    2     2     2        3.   4
        
        '''
        
        d= collections.defaultdict(list)
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                d[i+j].append(matrix[i][j])
        ans= []

        print(d)
        for entry in d.items():
            if entry[0] % 2 == 0:
                ans.extend(entry[1][::-1])
            else:
                ans.extend(entry[1])
        return ans