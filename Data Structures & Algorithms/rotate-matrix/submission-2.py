class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        up = 0
        down = n - 1
        left = 0
        right = n - 1
        curr_size = n - 1

        while up < down and left < right:
            for i in range(curr_size):
                top = matrix[up][left + i]

                # left -> up
                matrix[up][left + i] = matrix[down - i][left]

                # down -> left
                matrix[down - i][left] = matrix[down][right - i]

                # right -> down
                matrix[down][right - i] = matrix[up + i][right]

                # up -> right
                matrix[up + i][right] = top

            # Move towards the inner layer
            up += 1
            down -= 1
            left += 1
            right -= 1
            curr_size -= 2