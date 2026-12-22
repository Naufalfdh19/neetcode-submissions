class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        n, m = len(matrix), len(matrix[0])

        zero_coordinates = set()
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    zero_coordinates.add(('h',i))
                    zero_coordinates.add(('v',j))

        for dr, idx in zero_coordinates:
            if dr == 'h':
                for k in range(m):
                    matrix[idx][k] = 0
            if dr == 'v':
                for l in range(n):
                    matrix[l][idx] = 0

        




        