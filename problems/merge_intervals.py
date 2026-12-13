'''
Merge Intervals (#56)

Given an array of `intervals` where `intervals[i] = [start_i, end_i]`, merge
all overlapping intervals, and return an array of the non-overlapping intervals
that cover all the intervals in the input.
'''

import heapq

# Time: O(nlogn)
# Auxiliary space: O(n)
def merge(intervals: list[list[int]]) -> list[list[int]]:
    intervals.sort()  # sorts the input and mutates its intervals

    result = []
    prev = intervals[0]
    for curr in intervals[1:]:
        if prev[1] >= curr[0]:
            prev[1] = max(prev[1], curr[1])
        else:
            result.append(prev)
            prev = curr
    result.append(prev)

    return result

'''
For intervals sorted by left bound, an adjacent pair either overlaps
(a[1] >= b[0]) or it does not (a[1] < b[0]). If they overlap, they need to be
merged. They can either overlap partially (a[1] < b[1]) or a may contain b
(a[1] >= b[1]). In either case, the right bound of the merged interval is the
greater of the two right bounds (a[1] = max(a[1], b[1])).
'''

# Cleaner, but maybe not as intuitive
# Time: O(nlogn)
# Auxiliary space: O(n)
def merge2(intervals: list[list[int]]) -> list[list[int]]:
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result


# Same sweep line algorithm used in insert_interval.py
# Time: O(nlogn)
# Auxiliary space: O(n)
def merge3(intervals: list[list[int]]) -> list[list[int]]:
    pq = []
    for start, end in intervals:
        heapq.heappush(pq, (start, -1))
        heapq.heappush(pq, (end, 1))

    intervals = []
    start, balance = None, 0
    while pq:
        i, val = heapq.heappop(pq)
        if start is None:
            start = i
        balance += val
        if balance == 0:
            intervals.append([start, i])
            start = None

    return intervals

'''
Using -1 to represent [ and 1 to represent ] allows [s to come off the heap
before ]s at the same coordinate. So for [[1, 4], [4, 5]], the [s are popped
first, and the balance reaches -2 before the ]s return it to zero. Thus, the
intervals are properly merged to form [1, 5].
'''

if __name__ == '__main__':
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    print(merge(intervals))
