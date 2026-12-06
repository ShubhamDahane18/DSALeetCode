class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        
        n = len(nums)

        st = set(nums)
        longest = 0

        for num in st:

            if num - 1 not in st:
                cnt = 1
                x = num

                while x + 1 in st:
                    x += 1
                    cnt += 1
                
                longest = max(longest, cnt)
        
        return longest