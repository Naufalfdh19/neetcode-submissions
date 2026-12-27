class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)

        carried = 1
        for i in range(n-1,-1,-1):
            if carried == 0:
                break
            num = digits[i]
            num += carried
            if num >= 10:
                num = num%10
                carried = 1
            else:
                carried = 0

            digits[i] = num
            
        if carried == 1:
            return [1]+digits

        return digits

            




