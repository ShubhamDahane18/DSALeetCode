class Solution {
public:
    string removeDigit(string number, char digit) {
        string ans = "";

        for(int i = 0; i < number.size(); i++){
            if(digit == number[i]){
                string candidate = number.substr(0, i) + number.substr(i + 1);

                if(candidate > ans){
                    ans = candidate;
                }
            }
        }

        return ans;
    }
};