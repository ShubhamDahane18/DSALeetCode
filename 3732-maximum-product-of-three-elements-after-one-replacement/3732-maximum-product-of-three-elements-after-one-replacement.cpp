class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        int maxEle = INT_MIN;
        int secondMaxEle = INT_MIN;

        for(int i = 0; i < nums.size(); i++){
            if(abs(nums[i]) > maxEle){
                secondMaxEle = maxEle;
                maxEle = abs(nums[i]);
            }
            else if(abs(nums[i]) > secondMaxEle){
                secondMaxEle = abs(nums[i]);
            }
        }

        return 1LL * maxEle * secondMaxEle * 1e5;
    }
};