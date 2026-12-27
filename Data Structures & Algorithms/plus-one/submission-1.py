class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)

        digits = digits[::-1]
        carried = 1
        for i in range(n):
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
            digits.append(carried)

        return digits[::-1]

            




