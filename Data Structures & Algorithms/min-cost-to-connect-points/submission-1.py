class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        adj = {(x,y): [] for x, y in points}

        for i in range(n):
            x1, y1 = points[i]
            for j in range(i+1, n):
                x2, y2 = points[j]
                cost = abs(x1-x2) + abs(y1-y2)
                adj[(x1,y1)].append((cost, x2, y2))
                adj[(x2,y2)].append((cost, x1, y1))
        # print(adj)
        pq = []
        heapq.heapify(pq)
        visited = set()
        x_start, y_start = points[0][0], points[0][1]

        heapq.heappush(pq, (0, x_start, y_start))

        res = 0
        while pq:
            cost, x, y = heapq.heappop(pq)
            # print(cost,x,y)
            if (x,y) in visited:
                continue

            visited.add((x,y))
            res += cost
            
            for cost_child, x_child, y_child in adj[(x,y)]:
                if (x_child, y_child) not in visited:
                    heapq.heappush(pq, (cost_child, x_child, y_child))

        return res
