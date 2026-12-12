class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1

        for i in reversed(range(len(digits))):
            curr_digits = digits[i]
            curr_digits += carry # prev add
            if curr_digits == 10:
                carry = 1
                digits[i] = 0
            else:
                digits[i] = curr_digits
                break

        if digits[0] == 0:
            return [1] + digits
        return digits