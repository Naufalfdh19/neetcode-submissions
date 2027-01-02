class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        l, r = 0, n-1
        while True:
            while r > 0 and nums[r] == val:
                r -= 1

            if l >= r:
                break

            if nums[l] == val:
                nums[l], nums[r] = nums[r], nums[l]
            l += 1

        count = 0
        for i in range(n-1,-1,-1):
            if nums[i] != val:
                break
            count += 1

        return n-count