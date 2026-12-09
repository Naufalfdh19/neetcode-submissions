class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])

        start_point = []
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    start_point.append((i,j,0))

        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        queue = deque(start_point)

        res = 0
        while queue:
            x, y, minute = queue.popleft()

            if minute > res:
                res = minute

            for dx, dy in directions:
                nx, ny = x+dx, y+dy

                if 0 <= nx < n and 0 <= ny < m :
                    if grid[nx][ny] == 1:
                        grid[nx][ny] = 2
                        queue.append((nx,ny,minute+1))
        
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    return -1

        return res