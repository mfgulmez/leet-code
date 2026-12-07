class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals = sorted(intervals, key= lambda x: x[0])
        
        i = 0
        while i < (len(intervals) - 1):
            start = intervals[i][0]
            end = intervals[i][1]
            next_start = intervals[i + 1][0]
            next_end = intervals[i + 1][1]
            
            if (start < next_end and end < next_start) or (next_start < end and next_end < start):
                i += 1
            else:
                min_start = min(start, next_start)
                max_end = max(end, next_end)
                intervals[i + 1] = [min_start, max_end]
                intervals.pop(i)
        return intervals