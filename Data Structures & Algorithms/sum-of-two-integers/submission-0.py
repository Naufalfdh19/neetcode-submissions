class Solution:
    def getSum(self, a: int, b: int) -> int:
        maks = 0xfffff
        while (maks&b > 0):
            a, b = a^b, (a&b) << 1
            
        return (maks&a) if b > 0 else a

