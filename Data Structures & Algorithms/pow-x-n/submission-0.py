class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0:
            return 0
        if n == 0:
            return 1

        curr_x = x
        shit_n = abs(n)
        condom = 1

        while shit_n:
            if shit_n & 1:
                condom *= curr_x
            curr_x *= curr_x
            shit_n >>= 1
        
        if n > 0:
            return condom
        else:
            return 1 / condom