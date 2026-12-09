"""Day 9: 斐波那契数列（Fibonacci）

斐波那契数列：F(0)=0, F(1)=1, 之后每一项是前两项之和。
0, 1, 1, 2, 3, 5, 8, 13, 21, ...
"""


def fibonacci(n):
    """返回第 n 个斐波那契数（n >= 0），用迭代实现，O(n) 时间、O(1) 空间。"""
    if n < 0:
        raise ValueError("n must be >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_sequence(n):
    """返回前 n 个斐波那契数构成的列表，如 n=6 -> [0, 1, 1, 2, 3, 5]。"""
    if n < 0:
        raise ValueError("n must be >= 0")
    return [fibonacci(i) for i in range(n)]


# 自测
assert fibonacci(0) == 0
assert fibonacci(1) == 1
assert fibonacci(2) == 1
assert fibonacci(6) == 8
assert fibonacci(10) == 55
assert fibonacci(20) == 6765
assert fibonacci_sequence(0) == []
assert fibonacci_sequence(1) == [0]
assert fibonacci_sequence(6) == [0, 1, 1, 2, 3, 5]
assert fibonacci_sequence(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
try:
    fibonacci(-1)
    raise AssertionError("负数应抛 ValueError")
except ValueError:
    pass

if __name__ == "__main__":
    print(fibonacci_sequence(10))
    print(fibonacci(20))
    print("All tests passed.")
