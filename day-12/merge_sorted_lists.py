"""Day 12: 合并两个有序列表（Merge Two Sorted Lists，双指针）

给定两个升序排列的整数列表 l1 和 l2，把它们合并成一个新的升序列表返回。
例如 l1 = [1, 2, 4]，l2 = [1, 3, 4]，合并后是 [1, 1, 2, 3, 4, 4]。
"""


def merge_sorted_lists(l1, l2):
    """双指针一次遍历合并，O(n + m) 时间、O(n + m) 空间。

    两个指针 i、j 分别指着 l1、l2 的开头，每次把较小的那个数
    放进结果并移动对应的指针；一边走完后，把另一边剩下的
    全部接在后面——剩下的本来就是有序的，不用再比较。
    """
    merged = []
    i, j = 0, 0
    while i < len(l1) and j < len(l2):
        if l1[i] <= l2[j]:
            merged.append(l1[i])
            i += 1
        else:
            merged.append(l2[j])
            j += 1
    merged.extend(l1[i:])
    merged.extend(l2[j:])
    return merged


# 自测
assert merge_sorted_lists([1, 2, 4], [1, 3, 4]) == [1, 1, 2, 3, 4, 4]
assert merge_sorted_lists([], [1, 2]) == [1, 2]
assert merge_sorted_lists([1, 2], []) == [1, 2]
assert merge_sorted_lists([], []) == []
assert merge_sorted_lists([1], [2]) == [1, 2]
assert merge_sorted_lists([2], [1]) == [1, 2]
assert merge_sorted_lists([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
assert merge_sorted_lists([-3, 0, 2], [-2, 1]) == [-3, -2, 0, 1, 2]
assert merge_sorted_lists([1, 1, 1], [1, 1]) == [1, 1, 1, 1, 1]
assert merge_sorted_lists([5], [1, 2, 3, 4]) == [1, 2, 3, 4, 5]

if __name__ == "__main__":
    print(merge_sorted_lists([1, 2, 4], [1, 3, 4]))
    print(merge_sorted_lists([1, 3, 5], [2, 4, 6]))
    print("All tests passed.")
