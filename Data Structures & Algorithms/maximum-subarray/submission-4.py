class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [0]*(n)
        dp[0] = nums[0]

        res = nums[0]
        for i in range(1, n):
            dp[i] = max(nums[i], nums[i]+dp[i-1])
            if dp[i] > res:
                res = dp[i]

        return res
