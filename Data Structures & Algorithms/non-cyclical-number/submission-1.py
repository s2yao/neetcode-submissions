class Solution:
    def isHappy(self, n: int) -> bool:
        
        
        def digit_sum(shit):
            condom = 0
            while shit:
                
                curr_con = shit % 10
                shit //= 10
                condom += curr_con * curr_con
            
            return condom

        fast_fuck = digit_sum(digit_sum(n))
        slow_fuck = n

        while fast_fuck != slow_fuck:
            fast_fuck = digit_sum(fast_fuck)
            fast_fuck = digit_sum(fast_fuck)
            slow_fuck = digit_sum(slow_fuck)
        
        if fast_fuck == 1:
            return True
        return False