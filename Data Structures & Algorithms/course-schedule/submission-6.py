class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses
        preMap = {i: []  for i in range(n)}
        
        for src, dst in prerequisites:
            preMap[src].append(dst)

        visited = set()
        def dfs(src):
            if src in visited:
                return False
            if preMap[src] == []:
                return True

            visited.add(src)

            for pre in preMap[src]:
                if not dfs(pre): return False
            
            visited.remove(src)
            preMap[src] = []

            return True

        for i in range(n):
            if not dfs(i): return False
        
        return True

