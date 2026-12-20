class Solution {
public:

    int kadanesMax(vector<int>&nums){
        int currSum = nums[0];
        int maxSum = nums[0];

        for(int i = 1; i < nums.size(); i++){
            currSum = max(nums[i], currSum + nums[i]);
            maxSum = max(maxSum, currSum);
        }

        return maxSum;
    }

    int kadanesMin(vector<int>&nums){
        int currSum = nums[0];
        int minSum = nums[0];

        for(int i = 1; i < nums.size(); i++){
            currSum = min(nums[i], currSum + nums[i]);
            minSum = min(minSum, currSum);
        }

        return minSum;
    }

    int maxSubarraySumCircular(vector<int>& nums) {
        int n = nums.size();
        int SUM = accumulate(nums.begin(), nums.end(), 0);
        // int SUM = 0;
        // for(int num: nums){
        //     SUM += num;
        // }

        int maxSum = kadanesMax(nums);
        int minSum = kadanesMin(nums);
        int circularSum = SUM - minSum;

        if(maxSum > 0){
            maxSum = max(maxSum, circularSum);
        }

        return maxSum;
    }
};