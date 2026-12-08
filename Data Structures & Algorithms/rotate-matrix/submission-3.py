class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        up = 0
        down = n - 1
        left = 0
        right = n - 1
        curr_size = n

        while left < right and up < down:
            for i in range(curr_size - 1):
                curr_up = matrix[up][left + i]

                # update up from left
                matrix[up][left + i] = matrix[down - i][left]

                # update left from down
                matrix[down - i][left] = matrix[down][right - i]

                # update down from right
                matrix[down][right - i] = matrix[up + i][right]

                # update right from up
                matrix[up + i][right] = curr_up

            left += 1
            up += 1
            down -= 1
            right -= 1
            curr_size -= 2
        