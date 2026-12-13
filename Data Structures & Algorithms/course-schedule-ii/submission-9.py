class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        n = numCourses
        preMap = {i: []  for i in range(n)}

        for src, dst in prerequisites:
            preMap[src].append(dst)
        
        # print(preMap)

        def dfs(src):
            if src in visited:
                return False
            if preMap[src] == []:
                return True


            visited.add(src)

            for pre in preMap[src]:
                if not dfs(pre): return False

            if src not in outcomeSet:
                outcome.appendleft(src)
                outcomeSet.add(src)
            
            visited.remove(src)
            preMap[src] = []
            
            return True

        outcome = deque()
        outcomeSet = set()
        visited = set()
        for i in range(n):
            if not dfs(i): return []

        for i in range(n):
            if i not in outcomeSet:
                outcome.append(i)

        return list(outcome)[::-1]