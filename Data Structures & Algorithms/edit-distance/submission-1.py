class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n, m = len(word1), len(word2)

        memo = {}
        def dfs(i, j):     
            if i == n:
                return m - j
            if j == m:
                return n - i

            if (i,j) in memo:
                return memo[(i,j)]

            res = 0
            if i < n and j < m and word1[i] == word2[j]:
                res = dfs(i+1,j+1)
            else:
                res = min(dfs(i+1,j), dfs(i,j+1), dfs(i+1,j+1))+1
            
            memo[(i,j)] = res

            return res

        final = dfs(0,0)

        return final