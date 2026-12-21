class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = {i: [] for i in range(n)}

        for source, destin, price in flights:
            adj[source].append((destin,price))
        
        res = float("inf")
        visited = set()
        queue = []
        
        visited.add(src)
        heapq.heapify(queue)
        queue.append((0,src,0,visited))

        res = float("inf")
        while queue:
            price, source, stop, visit = heapq.heappop(queue)
            
            if source == dst and price < res and stop <= k+1:
                res = price
                break

            for destin_c, price_c in adj[source]:
                if destin_c not in visit:
                    visit.add(destin_c)
                    heapq.heappush(queue, (price_c+price, destin_c, stop+1, visit.copy()))
                    visit.remove(destin_c)
                    

        return res if res != float("inf") else -1