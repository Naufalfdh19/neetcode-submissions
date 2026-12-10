class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        n, m = len(heights), len(heights[0])

        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        reachedPacific = [[False]*m for _ in range(n)]
        reachedAtlantic = [[False]*m for _ in range(n)]

        pacific_start_point = [(n-1,0),(0,m-1)]
        atlantic_start_point = [(n-1,0),(0,m-1)]

        for row in range(n-1):
            pacific_start_point.append((row,0))
        for col in range(m-1):
            pacific_start_point.append((0,col))
        for row in range(1,n-1):
            atlantic_start_point.append((row,m-1))
        for col in range(1,m-1):
            atlantic_start_point.append((n-1,col))


        queue = deque(pacific_start_point)
        visited = [[False]*m for _ in range(n)]
        while queue:
            x, y = queue.popleft()

            visited[x][y] = True
            reachedPacific[x][y] = True
            
            for dx, dy in directions:
                nx, ny = x+dx, y+dy

                if 0 <= nx < n and 0 <= ny < m :
                    if heights[nx][ny] >= heights[x][y] and not visited[nx][ny]:
                        queue.append((nx,ny))

        queue = deque(atlantic_start_point)
        visited = [[False]*m for _ in range(n)]
        while queue:
            x, y = queue.popleft()

            visited[x][y] = True
            reachedAtlantic[x][y] = True
            
            for dx, dy in directions:
                nx, ny = x+dx, y+dy

                if 0 <= nx < n and 0 <= ny < m :
                    if heights[nx][ny] >= heights[x][y] and not visited[nx][ny]:
                        queue.append((nx,ny))

        res = []

        for i in range(n):
            for j in range(m):
                if reachedPacific[i][j] and reachedAtlantic[i][j]:
                    res.append((i,j))

        return res