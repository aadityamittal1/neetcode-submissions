"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0

        intervals.sort(key = lambda x: x.start)

        earliest_end = [intervals[0].end]
        heapq.heapify(earliest_end)
        count = 1
        for k in range(1, len(intervals)):
            if intervals[k].start < earliest_end[0]:
                count += 1
                heapq.heappush(earliest_end, intervals[k].end)
            else:
                heapq.heappop(earliest_end)
                heapq.heappush(earliest_end, intervals[k].end)
        return count

        