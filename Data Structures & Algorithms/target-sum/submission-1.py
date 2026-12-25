class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)

        memo = {}
        def dfs(idx, total):
            if idx >= n:
                if total == target:
                    return 1
                return 0
            
            if (idx,total) in memo:
                return memo[(idx,total)]
        
            res = dfs(idx+1, total-nums[idx])+dfs(idx+1, total+nums[idx])
            
            memo[(idx,total)] = res

            return res

        final = dfs(0,0)

        return final 