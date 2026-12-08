class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        if len(intervals) < 2:
            return intervals
        curr_start = intervals[0][0]
        curr_end = intervals[0][1]
        ret = []

        for i in range(1, len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]
            if start <= curr_end:
                curr_start = min(curr_start, start)
                curr_end = max(curr_end, end)
            else:
                ret.append([curr_start, curr_end])
                curr_start = start
                curr_end = end
        last_interval = intervals[-1]
        sec_last_interval = intervals[-2]
        if sec_last_interval[0] <= last_interval[1]:
            ret.append([curr_start, curr_end])

        return ret