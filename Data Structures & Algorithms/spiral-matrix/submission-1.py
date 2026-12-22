class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        n, m = len(matrix), len(matrix[0])
        
        directions = {(0,1): (1,0), (1,0): (0,-1), (0,-1): (-1,0), (-1,0): (0,1)}
        face = (0,1)
        res = [matrix[0][0]]
        visited = set()
        r, c = 0, 0

        def is_blocked(face, r, c):
            if face == (0,1):
                if c+1 >= m or (r,c+1) in visited:
                    return True
            elif face == (1,0):
                if r+1 >= n or (r+1,c) in visited:
                    return True
            elif face == (0,-1): 
                if c-1 < 0 or (r,c-1) in visited:
                    return True
            elif face == (-1,0):
                if r-1 < 0 or (r-1,c) in visited:
                    return True
            
            return False

        visited.add((r,c))
        while len(res) < m*n:
            if is_blocked(face, r, c): 
                face = directions[face]

            r, c = r+face[0], c+face[1]

            res.append(matrix[r][c])

            visited.add((r,c))

        return res

        
            

