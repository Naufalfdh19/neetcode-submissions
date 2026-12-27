class Solution:
    def isOverlap(self,x1,y1,x2,y2):
        if y1 < x2:
            return False
        
        return True

    def partitionLabels(self, s: str) -> List[int]:
        n = len(s)

        # create interval
        intervals_map = {}
        for i in range(n):
            char = s[i]
            if char not in intervals_map:
                intervals_map[char] = [i]
            else:
                if len(intervals_map[char]) == 1:
                    intervals_map[char].append(i)
                else:
                    intervals_map[char][-1] = i
        
        intervals = [val*2 if len(val) == 1 else val for _, val in intervals_map.items()]
        m = len(intervals)

        # create new intervals so there is no overlapping intervals left
        new_intervals = [intervals[0]]
        for i in range(1, m):
            x1, y1 = new_intervals[-1]
            x2, y2 = intervals[i]
            if self.isOverlap(x1,y1,x2,y2):
                new_intervals[-1] = [min(x1,x2), max(y1,y2)]
            else:
                new_intervals.append([x2,y2])
            
        res = []
        for interval in new_intervals:
            res.append(interval[1]-interval[0]+1)

        return res