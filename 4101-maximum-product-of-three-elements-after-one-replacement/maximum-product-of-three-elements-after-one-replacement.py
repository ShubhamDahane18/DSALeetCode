class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        maxEle = float("-inf")
        secondMaxEle = float("-inf")

        for num in nums:
            if abs(num) > maxEle:
                secondMaxEle = maxEle
                maxEle = abs(num)
            elif abs(num) > secondMaxEle:
                secondMaxEle = abs(num)
        
        return maxEle * secondMaxEle * 100000