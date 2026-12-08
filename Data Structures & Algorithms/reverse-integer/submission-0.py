class Solution:
    def reverse(self, x: int) -> int:
        MAX = 2147483647
        MIN = -2147483648
        ret = 0

        while x:
            curr_digit = int(math.fmod(x, 10))
            x = int(x / 10)

            if ret > MAX // 10 or (ret == MAX // 10 and curr_digit > MAX % 10):
                return 0

            if ret < -214748364 or (ret == -214748364 and curr_digit < -8):
                return 0
            
            ret = ret * 10 + curr_digit
        
        return ret