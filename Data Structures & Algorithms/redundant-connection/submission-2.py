class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:    
        preMap = {}
        for src, dst in edges:
            if src not in preMap:
                preMap[src] = []
            if dst not in preMap:
                preMap[dst] = []
        
            preMap[src].append(dst)
            preMap[dst].append(src)
 

        # print(preMap)

        res = []
        visited = set()
        def dfs(src, parent, bucket):
            nonlocal res 

            if src in visited:
                if len(res) == 0:
                    res = bucket
                return

            # print(parent, src, bucket)
            visited.add(src)
            for pre in preMap[src]:
                if parent != pre:
                    dfs(pre, src, bucket+[pre])

        for start in preMap:
            if start not in visited:
                dfs(start, -1, [start])
                
        for i in range(len(res)):
            point = res[i]
            if point == res[-1]:
                res = res[i+1:]
                break

        preModel = set()
        for i in range(1, len(res)):
            dst = res[i]
            src = res[i-1]
            preModel.add((src,dst))
            preModel.add((dst,src))

        final = []
        for edge in edges:
            if tuple(edge) in preModel:
                final = edge


        return final
