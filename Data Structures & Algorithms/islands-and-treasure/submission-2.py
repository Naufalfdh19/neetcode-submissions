class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        n, m = len(grid), len(grid[0])

        start_point = []
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    start_point.append((i,j))

        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        queue = deque(start_point)

        while queue:
            x, y = queue.popleft()

            for dx, dy in directions:
                nx, ny = x+dx, y+dy

                if 0 <= nx < n and 0 <= ny < m :
                    if grid[nx][ny] == 2147483647:
                        grid[nx][ny] = grid[x][y] + 1
                        queue.append((nx,ny))
            




