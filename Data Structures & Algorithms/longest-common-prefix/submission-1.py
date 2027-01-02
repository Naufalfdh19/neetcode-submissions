class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n, m = len(strs), len(min(strs))
        longest_idx = 0

        for i in range(m):
            char = strs[0][i]
            is_all_same = True
            for j in range(1, n):
                if char != strs[j][i]:
                    is_all_same = False
            
            if not is_all_same:
                break
            else:
                longest_idx += 1

        return strs[0][:longest_idx]