class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        res = 0

        i = 0
        while i < n:
            l, r = i, i

            while l >= 0 and r < n and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1
            
            if i+1 >= n or s[i] != s[i+1]:
                i += 1
                continue

            l, r = i, i+1

            while l >= 0 and r < n and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1
        
            i += 1
        
        return res

