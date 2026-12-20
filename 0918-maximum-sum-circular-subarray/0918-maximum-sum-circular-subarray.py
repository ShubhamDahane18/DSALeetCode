class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        n = len(nums)

        currMinSum = nums[0]
        minSum = nums[0]

        currMaxSum = nums[0]
        maxSum = nums[0]

        # total = sum(nums)
        total = 0
        for num in nums:
            total += num

        for i in range(1, n):
            currMinSum = min(nums[i], currMinSum + nums[i])
            minSum = min(minSum, currMinSum)

            currMaxSum = max(nums[i], currMaxSum + nums[i])
            maxSum = max(maxSum, currMaxSum)

        circularSum = total - minSum

        if maxSum > 0:
            maxSum = max(maxSum, circularSum)
        
        return maxSum