class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        memo = {}
        def dfs(idx, total):    
            if total < 0:
                return 0
            if total == 0:
                return 1

            if (idx,total) in memo:
                return memo[(idx,total)]

            res = 0
            for i in range(idx, n):
                coin = coins[i]
                res += dfs(i, total-coin)

            memo[(idx,total)] = res

            return res

        final = dfs(0,amount)

        return final