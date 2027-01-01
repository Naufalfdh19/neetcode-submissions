class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        n = columnNumber
        letters = {}
        for i, char in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
            letters[i] = char

        res = ""
        while n > 0:
            n -= 1
            remaining = n%26
            if 0 <= remaining <= 25:
                res += letters[remaining]
            n //= 26
            

        return res[::-1]