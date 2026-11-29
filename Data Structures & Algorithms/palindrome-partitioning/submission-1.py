class Solution:

    def partition(self, s: str) -> List[List[str]]:
        
        res = []

        memo = {}


        def isPalindrome(string):
            if string in memo:
                return memo[string]

            l, r = 0, len(string)-1

            while l < r:
                if string[l] != string[r]:
                    memo[string] = False
                    return False
                l += 1
                r -= 1
            
            memo[string] = True

            return True

        def backtrack(start, bucket):
            if start >= len(s):
                res.append(bucket.copy())
                return 

            for end in range(start,len(s)):
                piece = s[start:end+1]
                if isPalindrome(piece):
                    bucket.append(piece)
                    backtrack(end+1,bucket)
                    bucket.pop()
            

        backtrack(0,[])    

        return res 

    