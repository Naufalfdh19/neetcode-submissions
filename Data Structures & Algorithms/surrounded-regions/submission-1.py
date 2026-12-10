class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n, m = len(board), len(board[0])

        visited = [[False]*m for _ in range(n)]
        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        for i in range(n):
            for j in range(m):
                bucket = []
                if board[i][j] == "O" and not visited[i][j]:
                    isChange = True
                    queue = deque()
                    queue.append((i,j))
                    visited[i][j] = True
                    while queue:
                        x, y = queue.popleft()
                        if x == 0 or x == n-1 or y == 0 or y == m-1:
                            isChange = False

                        bucket.append((x,y))
                    
                        for dx, dy in directions:
                            nx, ny = x+dx, y+dy
                            if 0 <= nx < n and 0 <= ny < m and not visited[nx][ny]:
                                if board[nx][ny] != "O":
                                    continue
                                visited[nx][ny] = True
                                queue.append((nx,ny))
                    if isChange:
                        for k, l in bucket:
                            board[k][l] = "X"

