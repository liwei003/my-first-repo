"""Day 7: 冒泡排序

把一个无序列表按从小到大排好序。
冒泡排序的思路：每一轮从头比较相邻两个数，把大的往后“冒”，
一轮下来最大的数沉到最后；下一轮就不用再看已经排好的尾巴。
如果某一轮一次交换都没发生，说明已经排好了，可以提前结束。
"""

from typing import List


def bubble_sort(nums: List[int]) -> List[int]:
    """返回排好序的新列表，不改动原列表。"""
    arr = list(nums)
    n = len(arr)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    cases = [
        [5, 2, 9, 1, 7],
        [3, 3, 1, 2],
        [1, 2, 3],
        [],
        [42],
    ]
    for case in cases:
        print(f"{case} -> {bubble_sort(case)}")


# 自测
assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
assert bubble_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
assert bubble_sort([1, 2, 3]) == [1, 2, 3]
assert bubble_sort([]) == []
assert bubble_sort([42]) == [42]
assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
assert bubble_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
original = [5, 2, 9]
assert bubble_sort(original) == [2, 5, 9]
assert original == [5, 2, 9]  # 原列表不被改动
print("全部自测通过")
