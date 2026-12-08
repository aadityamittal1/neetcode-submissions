class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals, key = lambda x: x[0])
        ans = [intervals[0]]
        for i in range(1, len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]
            if start <= ans[-1][1]:
                ans[-1][0] = min(ans[-1][0], start)
                ans[-1][1] = max(ans[-1][1], end)
            else:
                ans.append([start, end])
        return ans
