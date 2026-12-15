"""Day 15: 最大子数组和（Maximum Subarray，Kadane 算法）

给定一个整数数组 nums，找出一个具有最大和的连续子数组
（子数组最少包含一个元素），返回其最大和。

例如 nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]，
连续子数组 [4, -1, 2, 1] 的和最大，为 6；
nums = [1]，最大和为 1；
nums = [5, 4, -1, 7, 8]，整个数组的和最大，为 23。
"""


def max_subarray(nums):
    """Kadane 算法，O(n) 时间、O(1) 空间。

    从左到右扫一遍，current 表示「以当前元素结尾的最大子数组和」：
    要么把当前元素接在前面的子数组后面（current + x），
    要么从当前元素重新开始（x），取较大的那个。
    只要 current 变成负数，后面接什么都会被它拖累，
    下一步自然会选择重新开始——这正是它快的关键。
    best 记录扫到目前为止见过的最大 current。
    """
    if not nums:
        raise ValueError("nums 不能为空")
    current = nums[0]
    best = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


# 自测
assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
assert max_subarray([1]) == 1
assert max_subarray([5, 4, -1, 7, 8]) == 23
assert max_subarray([-1]) == -1
assert max_subarray([-3, -1, -2]) == -1  # 全负数时取最大的那个
assert max_subarray([1, 2, 3, 4]) == 10
assert max_subarray([8, -19, 5, -4, 20]) == 21
assert max_subarray([0, 0, 0]) == 0

if __name__ == "__main__":
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    print(max_subarray([5, 4, -1, 7, 8]))
    print("All tests passed.")
