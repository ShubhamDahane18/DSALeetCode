class Solution {
public:
    int maxSubarraySumCircular(vector<int>& nums) {
        int n = nums.size();
        int total = accumulate(nums.begin(), nums.end(), 0);
        // int total = 0;
        // for(int num: nums){
        //     total += num;
        // }

        int currMinSum = nums[0];
        int minSum = nums[0];

        int currMaxSum = nums[0];
        int maxSum = nums[0];

        for(int i = 1; i < n; i++){
            currMinSum = min(nums[i], currMinSum + nums[i]);
            minSum = min(minSum, currMinSum);

            currMaxSum = max(nums[i], currMaxSum + nums[i]);
            maxSum = max(maxSum, currMaxSum);
        }
        
        int circularSum = total - minSum;

        if(maxSum > 0){
            maxSum = max(maxSum, circularSum);
        }

        return maxSum;
    }
};