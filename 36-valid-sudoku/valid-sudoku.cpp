class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        unordered_map<int, unordered_set<char>> rows;
        unordered_map<int, unordered_set<char>> cols;
        unordered_map<int, unordered_set<char>> squares;

        for(int r = 0; r < 9; r++){
            for(int c = 0; c < 9; c++){

                if(board[r][c] == '.'){
                    continue;
                }

                char num = board[r][c];
                int box = (r / 3) * 3 + (c / 3);

                if(rows[r].count(num) ||
                    cols[c].count(num) ||
                    squares[box].count(num)){
                        return false;
                    }
                
                rows[r].insert(num);
                cols[c].insert(num);
                squares[box].insert(num);
            }
        }

        return true;
    }
};