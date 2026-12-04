"""Day 4: binary search (二分查找)

在有序列表中查找目标值，每次取中间元素比较，
排除一半区间，直到找到目标或区间为空。

时间复杂度：O(log n)，空间复杂度：O(1)。
"""


def binary_search(arr, target):
    """返回 target 在有序列表 arr 中的下标，未找到返回 -1。"""
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


# 自测
assert binary_search([1, 3, 5, 7, 9], 7) == 3
assert binary_search([1, 3, 5, 7, 9], 1) == 0
assert binary_search([1, 3, 5, 7, 9], 9) == 4
assert binary_search([1, 3, 5, 7, 9], 4) == -1
assert binary_search([], 1) == -1
assert binary_search([5], 5) == 0
assert binary_search([5], 6) == -1

if __name__ == "__main__":
    print(binary_search([1, 3, 5, 7, 9], 7))  # 3
    print(binary_search([1, 3, 5, 7, 9], 4))  # -1
    print("All tests passed.")
