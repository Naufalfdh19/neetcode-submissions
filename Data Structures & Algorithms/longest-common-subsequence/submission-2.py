class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n, m = len(text1), len(text2)
        dp = [[0]*(m+1) for  _ in range(n+1)]

        queue = deque()
        visited = set()
        res = 0
        i, j = 0, 0
        queue.append((i,j))
        while queue:
            ci, cj = queue.popleft()

            if dp[ci][cj] > res:
                res = dp[ci][cj]

            if ci >= n or cj >= m:
                continue

            if text1[ci] == text2[cj]:
                if 0 <= ci+1 <= n and 0 <= cj+1 <= m:
                    dp[ci+1][cj+1] = max(dp[ci+1][cj+1], dp[ci][cj] + 1)
                    if (ci+1,cj+1) not in visited:
                        queue.append((ci+1,cj+1))
                        visited.add((ci+1,cj+1))
            else:
                if 0 <= ci+1 <= n:
                    dp[ci+1][cj] = max(dp[ci+1][cj], dp[ci][cj])
                    if (ci+1,cj) not in visited:
                        queue.append((ci+1,cj))
                        visited.add((ci+1,cj))
                if 0 <= cj+1 <= m:
                    dp[ci][cj+1] = max(dp[ci][cj+1], dp[ci][cj])
                    if (ci,cj+1) not in visited:
                        queue.append((ci,cj+1))
                        visited.add((ci,cj+1))

        return res

# cat tac