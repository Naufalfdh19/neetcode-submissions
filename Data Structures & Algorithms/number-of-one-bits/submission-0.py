class Solution:
    def hammingWeight(self, n: int) -> int:
        power = 0
        for i in range(32, -1, -1):
            if 2**i <= n:
                power = i
                break
        
        res = 0
        while n > 0:
            if n-2**power < 0:
                power -= 1
                continue
            
            n -= 2**power

            res += 1
            power -= 1

        return res