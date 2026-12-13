class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        
        n = len(nums)
        cnt = 0

        mpp = {}

        for i in range(n):

            comp = k - nums[i]

            if mpp.get(comp, 0) > 0:
                cnt += 1
                mpp[comp] -= 1
            else:
                mpp[nums[i]] = mpp.get(nums[i], 0) + 1
        
        return cnt