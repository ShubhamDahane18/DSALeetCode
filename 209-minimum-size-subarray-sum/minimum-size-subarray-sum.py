class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        l = 0
        r = 0

        currSum = 0
        minLength = float("inf")

        while r < n:
            currSum += nums[r]

            while currSum >= target:
                currSum -= nums[l]
                minLength = min(minLength, r - l + 1)
                l += 1

            r += 1

        return 0 if minLength == float("inf") else minLength

