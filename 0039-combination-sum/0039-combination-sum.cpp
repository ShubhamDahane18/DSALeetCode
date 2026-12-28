class Solution {
public:

    void solve(vector<int>& candidates, int target, vector<vector<int>>& ans, vector<int>& path, int index){
        if(target == 0){
            ans.push_back(path);
            return;
        }

        if(target < 0){
            return;
        }

        if(index >= candidates.size()){
            return;
        }

        path.push_back(candidates[index]);
        solve(candidates, target - candidates[index], ans, path, index);
        path.pop_back();
        solve(candidates, target, ans, path, index + 1);
    }

    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        vector<vector<int>> ans;
        vector<int> path;
        int index = 0;
        solve(candidates, target, ans, path, 0);
        return ans;
    }
};