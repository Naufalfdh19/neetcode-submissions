class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        dp_max = [float("-inf")]*(n+1)
        dp_min = [float("inf")]*(n+1)
        dp_max[0] = 1
        dp_min[0] = 1 

        for i in range(n):
            dp_max[i+1] = max(nums[i], nums[i]*dp_max[i], nums[i]*dp_min[i])
            dp_min[i+1] = min(nums[i], nums[i]*dp_max[i], nums[i]*dp_min[i])
        
        return max(dp_max[1:])