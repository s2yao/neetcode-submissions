class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        height = len(matrix)
        width = len(matrix[0])
        up = 0
        down = height - 1
        left = 0
        right = width - 1
        ret = []

# [1,2,3,4],
# [5,6,7,8],
# [9,10,11,12]

        while up <= down and left <= right:
            # up
            if 0 <= up < height:
                for col in range(left, right + 1):
                    curr_ele = matrix[up][col]
                    ret.append(curr_ele)
            # print(ret)

            # right
            if 0 <= right < width:
                for row in range(up + 1, down + 1):
                    curr_ele = matrix[row][right]
                    ret.append(curr_ele)
            # print(ret)

            # down 
            if 0 <= down < height and up != down:
                for col in reversed(range(left, right)):
                    curr_ele = matrix[down][col]
                    ret.append(curr_ele)
            # print(ret)

            # left
            if 0 <= left < width and left != right:
                for row in reversed(range(up + 1, down)):
                    curr_ele = matrix[row][left]
                    ret.append(curr_ele)

            up += 1
            down -= 1
            left += 1
            right -= 1

            # print(up, down, left, right)
        
        return ret