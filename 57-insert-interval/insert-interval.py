class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        i = 0
        interval_inserted = False
        while i < len(intervals) and interval_inserted == False:
            start = intervals[i][0]
            end = intervals[i][1]
            new_start = newInterval[0]
            new_end = newInterval[1]
            
            if (new_start < end and new_end < start):
                intervals.insert(i, newInterval)
            elif (start < new_end and end < new_start):
                i += 1
            else:
                min_start = min(start, new_start)
                max_end = max(end, new_end)
                intervals.pop(i)
                intervals.insert(i, [min_start, max_end])
                interval_inserted = True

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
        if interval_inserted == False:
            intervals.append(newInterval)
        return intervals