class Solution:
    def convert(self, s: str, numRows: int) -> str:
        '''
        P. A. Y. P. A. L. I. S. H. I. R. I. N. G
        0  1. 2. 3. 4. 5  6. 7  8  9  10 11 12 13

        P. A. H. N. A. P. L. S. I. I. G. Y. I. R. 
        0  4  8  12 1  3  5  7. 9. 11 13 2  6. 10
        '''
        if numRows == 1: 
            return s
        rows = [""] * numRows
        backward = True
        index = 0

        for char in s:
            rows[index] += char
            # print(index, rows)
            if index == 0 or index == numRows - 1:
                backward = not backward
            if backward:
                index -= 1
            else:
                index += 1
        return "".join(rows)
        