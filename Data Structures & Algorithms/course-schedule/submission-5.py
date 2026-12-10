class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pairs = {}

        for src, dst in prerequisites:
            if src not in pairs:
                pairs[src] = []
            pairs[src].append(dst)

        memo = {}
        def helper(src, seen):
            if src in seen:
                return False
            
            if src in memo:
                return memo[src]

            seen.add(src)

            res = True
            if src in pairs:
                for dst in pairs[src]:
                    res = res and helper(dst, seen)
            
            seen.remove(src)

            memo[src] = res
            return res

        for src, _ in pairs.items():
            seen = set()
            if not helper(src, seen):
                return False
        
        return True

# 3 -> 1 -> 4 
# 3 -> 2 ->

