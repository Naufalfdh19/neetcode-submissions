class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        pairs = {}

        for dst, src in prerequisites:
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
                return []

        def createOrder(src):
            if src not in pairs:
                return 

            seen.add(src)

            for dst in pairs[src]:
                if dst not in seen:
                    createOrder(dst)

            outcome.append(src)
        


        outcome = []
        seen = set()
        for src, _ in pairs.items():
            if src not in seen:
                createOrder(src)

        final = outcome[::-1]
        finalMap = set()
        for num in final:
            finalMap.add(num)

        for i in range(numCourses):
            if i not in finalMap:
                final.append(i)
                
        return final
