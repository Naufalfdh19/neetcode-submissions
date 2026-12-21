class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        def is_overlap(l1, r1, l2, r2):
            if r1 < l2:
                return False
            else:
                return True
                

        intervals.append(newInterval)
        intervals.sort()

        res = [intervals[0]]
        for i in range(1, len(intervals)):
            l1, r1 = res[-1]
            l2, r2 = intervals[i]
            if is_overlap(l1, r1, l2, r2):
                res[-1] = [min(l1, l2), max(r1, r2)]
            else:
                res.append([l2,r2])

        return res