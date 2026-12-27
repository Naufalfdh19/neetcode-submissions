class Solution:
    def checkValidString(self, s: str) -> bool:
        n = len(s)

        memo = {}
        def dfs(idx,total):
            if total < 0:
                return False

            if idx >= n:
                if total == 0:
                    return True
                return False

            if (idx,total) in memo:
                return memo[(idx,total)]

            res = False
            if s[idx] == '(':
                res = res or dfs(idx+1,total+1)
            elif s[idx] == ')':
                res = res or dfs(idx+1,total-1)
            else:
                res = res or dfs(idx+1,total+1) or dfs(idx+1,total) or dfs(idx+1, total-1)

            memo[(idx,total)] = res

            return res

        final = dfs(0,0)
    
        return final
