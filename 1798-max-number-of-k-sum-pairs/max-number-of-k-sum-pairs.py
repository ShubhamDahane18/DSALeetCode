class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        n = len(nums)
        nums.sort()
        cnt = 0
        i = 0
        j = n - 1

        while i < j:

            if nums[i] + nums[j] == k:
                cnt += 1
                i += 1
                j -= 1
            
            elif nums[i] + nums[j] < k:
                i += 1
            
            else:
                j -= 1
        
        return cnt