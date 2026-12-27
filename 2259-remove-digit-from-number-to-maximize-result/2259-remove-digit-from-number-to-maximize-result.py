class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        
        n = len(number)

        for i in range(n - 1):

            if digit == number[i] and number[i + 1] > digit:
                return number[:i] + number[i + 1:]
        
        i = number.rfind(digit)
        return number[:i] + number[i + 1:]