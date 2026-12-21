class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        preMap = {i: [] for i in range(n)}

        for src, dst in edges:
            preMap[src].append(dst)
            preMap[dst].append(src)

        cycle = set()
        visited = set()
        def dfs(src, parent):
            if src in cycle:
                return False
            if src in visited:
                return True
            
            cycle.add(src)
            visited.add(src)
            # print(cycle)

            for pre in preMap[src]:
                if pre == parent: continue
                if not dfs(pre, src): return False
            
            cycle.remove(src)
            
            return True
        
      
        if not dfs(0, -1): 
            return False
        if len(visited) != n:
            return False

        
        return True


