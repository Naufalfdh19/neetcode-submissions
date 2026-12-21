class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        def is_overlap(l1, r1, l2, r2):
            if r1 <= l2:
                return False
            else:
                return True
                
        intervals.sort()

        res = [intervals[0]]
        for i in range(1, len(intervals)):
            l1, r1 = res[-1]
            l2, r2 = intervals[i]
            if not is_overlap(l1, r1, l2, r2):
                res.append([l2,r2])
            else:
                if r2 < r1:
                    res[-1] = [l2,r2]

        return len(intervals)-len(res)