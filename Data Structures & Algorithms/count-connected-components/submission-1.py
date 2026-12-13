class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if n <= 1:
            return 1

        preMap = {i: []  for i in range(n)}
        
        for src, dst in edges:
            preMap[src].append(dst)
            preMap[dst].append(src)

        visited = set()
        def dfs(src, parent):
            if src in visited:
                return 

            if preMap[src] == []:
                return

            # print(src, parent, preMap[src])
            visited.add(src)

            for pre in preMap[src]:
                if parent == pre:
                    continue
                dfs(pre, src)
            
            preMap[src] = []

            return 

        res = 0
        for i in range(n):
            if i not in visited:
                dfs(i,-1)
                # print(visited, i)
                res += 1

    
        return res