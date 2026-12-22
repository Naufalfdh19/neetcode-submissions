class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        n, m = len(matrix), len(matrix[0])

        zero_coordinates = set()
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    matrix[i][j] = 'A'
                    zero_coordinates.add((i,j))

        memo = set()
        for i, j in zero_coordinates:
            if ('h',i) not in memo:
                for k in range(m):
                    if matrix[i][k] != 'A':
                        matrix[i][k] = 0
                memo.add(('h',i))
            
            if ('v',j) not in memo:
                for l in range(n):
                    if matrix[l][j] != 'A':
                        matrix[l][j] = 0
                memo.add(('v',j))
    
        for i, j in zero_coordinates:
            matrix[i][j] = 0
        




        