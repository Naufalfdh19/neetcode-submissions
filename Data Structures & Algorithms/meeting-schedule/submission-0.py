"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        n = len(intervals)

        for i in range(n):
            start1, end1 = intervals[i].start, intervals[i].end
            for j in range(i+1, n):
                start2, end2 = intervals[j].start, intervals[j].end
                if end1 > start2 and end2 > start1:
                    return False


        return True