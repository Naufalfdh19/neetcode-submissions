class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n == 1:
            return True

        preMap = {i: []  for i in range(n)}
        
        for src, dst in edges:
            preMap[src].append(dst)
            preMap[dst].append(src)

        visited = set()
        def dfs(src, parent):
            if src in visited:
                return False
            if preMap[src] == []:
                return True

            visited.add(src)

            for pre in preMap[src]:
                if parent != pre and not dfs(pre, src): return False
            
            preMap[src] = []

            return True

        if not dfs(0,0):
            return False
        
        # print(visited)
        if len(visited) != n:
            return False
    
        return True
