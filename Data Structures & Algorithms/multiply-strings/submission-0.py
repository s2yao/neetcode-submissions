class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        m, n = len(num1), len(num2)
        result = [0] * (m + n)

        # Multiply each pair of digits
        for i in range(m):
            for j in range(n):
                product = int(num1[i]) * int(num2[j])
                result[i + j + 1] += product

        # Handle carries from right to left
        for i in reversed(range(m + n)):
            carry = result[i] // 10
            result[i] %= 10
            result[i - 1] += carry

        # Convert to string and remove leading zeros
        return "".join(map(str, result)).lstrip("0")