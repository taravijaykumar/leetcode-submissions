class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        '''
             1
            1 1
           1 2 1
          1 3 3 1
         1 4 6 4 1
        '''
        if numRows == 1:
            return [[1]]
        
        res = [[1]]
        for i in range(1, numRows): #3
            row = []
            for j in range(i+1): #4
                if j == 0 or j == i:
                    row.append(1)
                else:
                    row.append(res[i-1][j-1] + res[i-1][j])
            res.append(row)
            
        return res
                