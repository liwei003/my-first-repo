"""Day 6: 素数判断

判断一个整数是否为素数，并找出指定范围内的所有素数。
素数是指大于 1 且只能被 1 和自身整除的自然数。
"""


def is_prime(n: int) -> bool:
    """判断 n 是否为素数。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # 只需试除到 sqrt(n)，且只需试奇数
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """返回 [2, limit] 内的所有素数。"""
    return [n for n in range(2, limit + 1) if is_prime(n)]


if __name__ == "__main__":
    for n in (1, 2, 3, 4, 17, 25, 97, 100):
        print(f"{n}: {'素数' if is_prime(n) else '不是素数'}")
    print("100 以内的素数：", primes_up_to(100))


# 自测
assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(4) is False
assert is_prime(1) is False
assert is_prime(0) is False
assert is_prime(-7) is False
assert is_prime(17) is True
assert is_prime(25) is False
assert is_prime(97) is True
assert is_prime(100) is False
assert primes_up_to(10) == [2, 3, 5, 7]
assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert len(primes_up_to(100)) == 25
print("全部自测通过")
