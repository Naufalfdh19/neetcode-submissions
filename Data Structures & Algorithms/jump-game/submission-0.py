class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        
        pointer = n-1
        for i in range(n-2, -1, -1):
            if pointer-i <= nums[i]:
                pointer = i
        
        return pointer == 0


