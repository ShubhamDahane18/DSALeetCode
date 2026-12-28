class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        
        ans = []
        path = []
        index = 0

        def solve(candidates, target, ans, path, index):

            if target == 0:
                ans.append(path.copy())
                return
            
            if target < 0:
                return
            
            if index >= len(candidates):
                return
            
            path.append(candidates[index])
            solve(candidates, target - candidates[index], ans, path, index)
            path.pop()
            solve(candidates, target, ans, path, index + 1)


        solve(candidates, target, ans, path, index)
        return ans

