class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def bfs(r, c):
            queue = deque()
            queue.append((r,c))
            visited[r][c] = True

            while queue:
                cr, cc = queue.popleft()
                
                for dr, dc in direction:
                    nr, nc = cr+dr, cc+dc

                    if 0 <= nr < n and 0 <= nc < m and not visited[nr][nc] and grid[nr][nc] == '1': 
                        visited[nr][nc] = True
                        queue.append((nr,nc))

        n, m = len(grid), len(grid[0])

        visited = [[False]*m for _ in range(n)]
        direction = [(1,0),(0,1),(-1,0),(0,-1)]

        res = 0
        for i in range(n):  
            for j in range(m):
                if grid[i][j] == '1' and not visited[i][j]:
                    bfs(i,j)
                    res += 1
        

        

        return res
    