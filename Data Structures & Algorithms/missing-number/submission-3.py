class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)

        is_zero_exist = False
        for i in range(n):
            if nums[i] == 0:
                temp = nums[0]
                nums[0] = nums[i]
                nums[i] = temp
                is_zero_exist = True
        
        if not is_zero_exist:
            return 0
        
        for i in range(1, n):
            if abs(nums[i]) < len(nums):
                nums[abs(nums[i])] *= -1

        for i in range(1, n):
            if nums[i] > 0:
                return i

        return len(nums)
