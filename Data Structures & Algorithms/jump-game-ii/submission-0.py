class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)

        memo = {}
        def dfs(idx):
            if idx >= n-1:
                return 0
            
            if idx in memo:
                return memo[idx]

            res = float("inf")
            for i in range(1, nums[idx]+1):
                res = min(res, dfs(idx+i))
            
            memo[idx] = res+1

            return res+1

        final = dfs(0)
        # print(memo)

        return final