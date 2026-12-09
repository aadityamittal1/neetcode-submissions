"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) == 1:
            return True
        intervals.sort(key = lambda x: x.start)
        k = 1
        while k < len(intervals):
            if intervals[k].start < intervals[k-1].end:
                return False
            k += 1

        return True

