class Solution:
    def romanToInt(self, s: str) -> int:
        roman_to_integer = {
            "I": 1, "V": 5, "X": 10, "L": 50, 
            "C": 100, "D": 500, "M": 1000
        }
        n = len(s)

        res = 0
        prev = -1
        for i in range(n-1,-1,-1):
            curr = roman_to_integer[s[i]]
            if curr < prev:
                res -= curr
            else:
                res += curr
            prev = curr

        return res            
