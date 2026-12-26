class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        

        m = len(board)
        n = len(board[0])

        def dfs(r, c, idx, board, word):

            if idx == len(word):
                return True
            
            if r >= m or c >= n or r < 0 or c < 0:
                return False
            
            if board[r][c] != word[idx]:
                return False
            
            temp = board[r][c]
            board[r][c] = "$"

            up = dfs(r + 1, c, idx + 1, board, word)
            down = dfs(r - 1, c, idx + 1, board, word)
            left = dfs(r, c - 1, idx + 1, board, word)
            right = dfs(r, c + 1, idx + 1, board, word)

            board[r][c] = temp
            return up or down or left or right


        for r in range(m):
            for c in range(n):

                if board[r][c] == word[0] and dfs(r, c, 0, board, word):
                    return True
        
        return False
