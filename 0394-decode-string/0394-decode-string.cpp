class Solution {
public:
    string decodeString(string s) {
        int n = s.size();

        string currStr = "";
        int currNum = 0;
        stack<string>strSt;
        stack<int>numSt;

        for(char ch: s){
            if(isdigit(ch)){
                currNum = currNum * 10 + (ch - '0');
            }

            else if(ch == '['){
                strSt.push(currStr);
                numSt.push(currNum);
                currStr = "";
                currNum = 0;
            }

            else if(isalpha(ch)){
                currStr.push_back(ch);
            }

            else if(ch == ']'){
                int repeat = numSt.top();
                numSt.pop();

                string prevStr = strSt.top();
                strSt.pop();

                string temp = "";
                for(int i = 0; i < repeat; i++){
                    temp += currStr;
                }

                currStr = prevStr + temp;
                // currStr = prevStr + (currStr * repeat);
            }

        }

        return currStr;
    }
};