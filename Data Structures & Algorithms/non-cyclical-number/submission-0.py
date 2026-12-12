class Solution:
    def isHappy(self, n: int) -> bool:
        
        fuck = n
        
        def digit_sum(shit):
            condom = 0
            while shit:
                
                curr_con = shit % 10
                shit //= 10
                condom += curr_con * curr_con
            
            return condom

        seen = set()

        while fuck != 1:
            if fuck in seen:
                return False
            seen.add(fuck)
            fuck = digit_sum(fuck)
        
        return True