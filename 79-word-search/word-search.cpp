class Solution {
public:

    int m, n;

    bool dfs(int i, int j, int idx, vector<vector<char>>& board, string word){
        if(idx == word.length()){
            return true;
        }

        if(i >= m || j >= n || i < 0 || j < 0){
            return false;
        }

        if(board[i][j] != word[idx]){
            return false;
        }

        char temp = board[i][j];
        board[i][j] = '$';

        bool down = dfs(i + 1, j, idx + 1, board, word);
        bool up = dfs(i - 1, j, idx + 1, board, word);
        bool left = dfs(i, j - 1, idx + 1, board, word);
        bool right = dfs(i, j + 1, idx + 1, board, word);

        board[i][j] = temp;
        
        return down || up || left || right;
    }

    bool exist(vector<vector<char>>& board, string word) {
        m = board.size();
        n = board[0].size();

        for(int i = 0; i < m; i++){
            for(int j = 0; j < n; j++){
                if(board[i][j] == word[0]){
                    if(dfs(i, j, 0, board, word)){
                        return true;
                    }
                }
            }
        }

        return false;
    }
};