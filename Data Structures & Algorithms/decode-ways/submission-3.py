class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        memo = {n: 1}
        def dfs(pos):
            if pos+1 >= n:
                return 1

            if pos in memo:
                return memo[pos]

            res = 0
            if pos+1 < n and s[pos+1] in {str(i) for i in range(1,10)}:
                res += dfs(pos+1)
            if pos+2 < n and s[pos+1] == '1' and s[pos+2] in {str(i) for i in range(10)}:
                res += dfs(pos+2)
            if pos+2 < n  and s[pos+1] == '2' and s[pos+2] in {str(i) for i in range(7)}:
                res += dfs(pos+2)

            memo[pos] = res

            return res

        final = dfs(-1)

        return final