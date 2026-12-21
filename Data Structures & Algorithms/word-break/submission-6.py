class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)

        memo = {n: True}
        def dfs(i):
            if i > n:
                return False

            if i in memo:
                return memo[i]

            res = False
            for word in wordDict:
                # print(s[i:i+len(word)], word)
                if i+len(word) <= n and s[i:i+len(word)] == word:
                    res = res or dfs(i+len(word))

            memo[i] = res

            return res

        return dfs(0)