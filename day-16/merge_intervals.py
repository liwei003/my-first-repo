"""Day 16: 合并区间（Merge Intervals，排序 + 一次扫描）

给定一个区间数组 intervals，其中 intervals[i] = [start, end]，
合并所有重叠的区间，返回一个不重叠的区间数组。

例如 intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]，
[1, 3] 与 [2, 6] 重叠，合并为 [1, 6]，
结果为 [[1, 6], [8, 10], [15, 18]]；
intervals = [[1, 4], [4, 5]]，两个区间在 4 处相接，
也算重叠，合并为 [[1, 5]]。
"""


def merge_intervals(intervals):
    """先按起点排序，再从左到右扫一遍，O(n log n) 时间。

    排序之后，可能重叠的区间一定挨在一起：
    拿当前区间的起点和结果里最后一个区间的终点比，
    起点 <= 终点说明重叠（或相接），把终点扩到两者较大值；
    否则不重叠，把当前区间作为新的一段放进结果。
    """
    if not intervals:
        return []
    ordered = sorted(intervals, key=lambda x: x[0])
    merged = [list(ordered[0])]
    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return merged


# 自测
assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
assert merge_intervals([]) == []
assert merge_intervals([[1, 4]]) == [[1, 4]]
assert merge_intervals([[1, 4], [0, 4]]) == [[0, 4]]  # 未排序输入
assert merge_intervals([[1, 4], [2, 3]]) == [[1, 4]]  # 完全包含
assert merge_intervals([[1, 2], [3, 4], [5, 6]]) == [[1, 2], [3, 4], [5, 6]]  # 全不重叠

if __name__ == "__main__":
    print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
    print(merge_intervals([[1, 4], [4, 5]]))
    print("All tests passed.")
