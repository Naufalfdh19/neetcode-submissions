class Solution:
    def reverseBits(self, n: int) -> int:
        if n == 0:
            return 0

        power = 31
        res = ""
        while n > 0:
            if n-2**power < 0:
                power -= 1
                res += '0'
                continue
            
            n -= 2**power

            res += '1'  
            power -= 1

        return int(res[::-1],2)