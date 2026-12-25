class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n, m, o = len(s1), len(s2), len(s3)

        if n+m > o:
            return False

        memo = {}
        def dfs(i, j, k, substring):
            if substring == s3:
                return True
            
            if (i,j,k) in memo:
                return memo[(i,j,k)]

            if k >= o:
                return False
            
            res = False
            if i < n and j < m and s1[i] == s3[k] and s2[j] == s3[k]:
                res = res | dfs(i+1,j,k+1,substring+s1[i])
                res = res | dfs(i,j+1,k+1,substring+s2[j])
            elif i < n and s1[i] == s3[k]:
                res = res | dfs(i+1,j,k+1,substring+s1[i])
            elif j < m and s2[j] == s3[k]:
                res = res | dfs(i,j+1,k+1,substring+s2[j])
            else:
                return False

            memo[(i,j,k)] = res
            
            return res

        final = dfs(0,0,0,"")

        return final



            

            

