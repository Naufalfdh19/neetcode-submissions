class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)

        memo = {}
        for i in range(n):
            for j in range(n):
                memo[(i,j)] = matrix[i][j]
        
        for i in range(n):
            for j in range(n):
                matrix[i][j] = memo[(n-j-1,i)]

        


