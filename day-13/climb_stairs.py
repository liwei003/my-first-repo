"""Day 13: 爬楼梯（Climbing Stairs，动态规划）

每次可以爬 1 阶或 2 阶台阶，爬上 n 阶台阶一共有多少种不同的方法？

例如 n = 2，有 2 种（1+1、2）；n = 3，有 3 种（1+1+1、1+2、2+1）。
"""


def climb_stairs(n):
    """动态规划，O(n) 时间、O(1) 空间。

    到第 k 阶的方法数 = 到第 k-1 阶的方法数（最后一步爬 1 阶）
    + 到第 k-2 阶的方法数（最后一步爬 2 阶），即 f(k) = f(k-1) + f(k-2)，
    和斐波那契数列是同一个递推式。只保留前两项滚动即可，不用整个数组。
    """
    if n <= 1:
        return 1
    prev2, prev1 = 1, 1  # f(0)=1（原地不动算 1 种），f(1)=1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1


# 自测
assert climb_stairs(0) == 1
assert climb_stairs(1) == 1
assert climb_stairs(2) == 2
assert climb_stairs(3) == 3
assert climb_stairs(4) == 5
assert climb_stairs(5) == 8
assert climb_stairs(10) == 89
assert climb_stairs(20) == 10946
assert climb_stairs(30) == 1346269
assert climb_stairs(45) == 1836311903

if __name__ == "__main__":
    print(climb_stairs(5))
    print(climb_stairs(10))
    print("All tests passed.")
