"""Day 10: 两数之和（Two Sum，哈希表）

给定一个整数列表 nums 和目标值 target，返回两个不同下标 i、j，
使得 nums[i] + nums[j] == target。题目保证恰好有一组解。
"""


def two_sum(nums, target):
    """用哈希表一次遍历求解，O(n) 时间、O(n) 空间。

    边遍历边把“已经见过的数 -> 下标”存进字典：
    对当前数 x，只需看 target - x 是否已经出现过。
    """
    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    raise ValueError("no solution")


# 自测
assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
assert two_sum([3, 3], 6) == [0, 1]
assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
assert two_sum([0, 4, 3, 0], 0) == [0, 3]
try:
    two_sum([1, 2, 3], 100)
    raise AssertionError("无解应抛 ValueError")
except ValueError:
    pass

if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
    print(two_sum([3, 2, 4], 6))
    print("All tests passed.")
