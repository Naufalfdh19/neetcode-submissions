class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        if n == 1:
            return 0

        memo = {}
        def dfs(by, sel):
            if sel >= len(prices):
                return 0

            if (by,sel) in memo:
                return memo[(by,sel)]

            res = prices[sel]-prices[by]+dfs(sel+2,sel+3)
            res = max(res, dfs(by, sel+1), 0, dfs(by+1,sel+1))
            
            memo[(by,sel)] = res

            return res

        final = dfs(0,1)

        return final
        