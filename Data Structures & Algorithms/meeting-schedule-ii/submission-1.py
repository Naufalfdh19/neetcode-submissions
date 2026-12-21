"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        new_intervals = []
        for interval in intervals:
            new_intervals.append((interval.start, interval.end))

        heapq.heapify(new_intervals)

        rooms = []
        heapq.heapify(rooms)

        while new_intervals:
            start, end = heapq.heappop(new_intervals)
           
            if len(rooms) == 0:
                heapq.heappush(rooms, end) 
            elif start >= rooms[0]:
                heapq.heappop(rooms)
                heapq.heappush(rooms, end)
            else:
                heapq.heappush(rooms, end)
            # print(rooms[0])
            

        
        return len(rooms)

