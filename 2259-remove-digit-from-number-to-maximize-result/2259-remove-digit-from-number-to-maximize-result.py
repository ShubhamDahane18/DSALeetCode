class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        ans = ""

        for i in range(len(number)):

            if digit == number[i]:

                candidate = number[:i] + number[i + 1:]

                if candidate > ans:
                    ans = candidate
        
        return ans