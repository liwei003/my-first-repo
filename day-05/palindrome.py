"""Day 5: 回文判断 (palindrome check)

判断一个字符串（忽略大小写和非字母数字字符）或整数是否为回文。
回文：正着读和反着读都一样，例如 "level"、"A man, a plan, a canal: Panama"、121。
"""


def is_palindrome(text: str) -> bool:
    """忽略大小写与非字母数字字符，判断字符串是否为回文。"""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def is_palindrome_number(n: int) -> bool:
    """判断整数是否为回文（负数不是回文）。"""
    if n < 0:
        return False
    return is_palindrome(str(n))


if __name__ == "__main__":
    # 自测
    assert is_palindrome("level") is True
    assert is_palindrome("Level") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome_number(121) is True
    assert is_palindrome_number(123) is False
    assert is_palindrome_number(-121) is False
    assert is_palindrome_number(10) is False

    print(is_palindrome("level"))          # True
    print(is_palindrome("hello"))          # False
    print(is_palindrome_number(12321))     # True
    print("All tests passed!")
