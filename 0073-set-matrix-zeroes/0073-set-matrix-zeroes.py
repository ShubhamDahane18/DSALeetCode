class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        
        m = len(matrix)
        n = len(matrix[0])

        original = [row[:] for row in matrix]

        for i in range(m):
            for j in range(n):

                if original[i][j] == 0:
                    for k in range(n):
                        matrix[i][k] = 0
                    
                    for k in range(m):
                        matrix[k][j] = 0
        
        
