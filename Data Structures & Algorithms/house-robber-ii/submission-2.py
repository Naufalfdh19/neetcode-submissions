class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 2:
            return max(nums)

        n = len(nums)
        dp1 = [float("inf")]*(n)
        dp1[0] = nums[0]
        dp1[1] = max(dp1[0], nums[1])

        dp2 = [float("inf")]*(n)
        dp2[1] = nums[1]
        dp2[2] = max(dp2[1], nums[2])

        for i in range(2, n-1):
            dp1[i] = max(dp1[i-1], dp1[i-2]+nums[i])

        for i in range(3, n):
            dp2[i] = max(dp2[i-1], dp2[i-2]+nums[i])

        return max(dp1[-2],dp2[-1])
