class Solution {
public:
    int maxOperations(vector<int>& nums, int k) {
        int n = nums.size();
        unordered_map<int,int> mpp;
        int cnt = 0;

        for(int i = 0; i < n; i++){
            int comp = k - nums[i];
            if(mpp[comp] > 0){
                cnt++;
                mpp[comp]--;
            }
            else{
                mpp[nums[i]]++;
            }
        }
    
        return cnt;
    }
};