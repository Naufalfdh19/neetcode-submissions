class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        seen = defaultdict(int)

        for num in nums:
            seen[num] += 1

        for num in nums:
            if seen[num] == 1:
                return num
        
        

