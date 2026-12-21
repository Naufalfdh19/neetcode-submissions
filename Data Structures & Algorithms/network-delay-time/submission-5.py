class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        preMap = {i: [] for i in range(1,n+1)}

        for src, dst, time in times:
            preMap[src].append((time, dst))

        pq = []
        heapq.heapify(pq)
        heapq.heappush(pq, (0,k))

        djikstra = [float("inf")]*(n+1)
        djikstra[0] = 0
        
        while pq:
            time, src = heapq.heappop(pq)

            if time >= djikstra[src]:
                continue

            djikstra[src] = min(djikstra[src], time)

            for newtime, dst in preMap[src]:
                heapq.heappush(pq, (time+newtime, dst))

        res = max(djikstra)
        if res == float("inf"):
            return -1

        return res


