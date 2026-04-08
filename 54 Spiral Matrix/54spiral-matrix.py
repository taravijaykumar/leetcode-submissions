class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        VISITED = 101
        rows, columns = len(matrix), len(matrix[0])
        # Four directions that we will move: right, down, left, up.
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        current_direction = 0
        
        row = col = 0

        result = [matrix[0][0]]
        matrix[0][0] = VISITED

        while len(result) < rows * columns:

            while True:
                next_row = row + directions[current_direction][0]
                next_col = col + directions[current_direction][1]

                if not (0 <= next_row < rows and 0 <= next_col < columns):
                    break
                if matrix[next_row][next_col] == VISITED:
                    break

                row, col = next_row, next_col
                result.append(matrix[row][col])
                matrix[row][col] = VISITED


            current_direction = (current_direction + 1) % 4

        return result