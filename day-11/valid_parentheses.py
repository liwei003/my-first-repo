"""Day 11: 有效括号（Valid Parentheses，栈）

给定一个只包含 '()[]{}' 六种字符的字符串 s，判断它是否有效。
有效的条件：左括号必须用相同类型的右括号闭合，闭合顺序正确，
且每个右括号都有对应的左括号。
"""


def is_valid(s):
    """用栈一次遍历求解，O(n) 时间、O(n) 空间。

    遇到左括号就压栈；遇到右括号就看栈顶是不是对应的左括号：
    是就弹栈继续，不是（或栈已空）就返回 False。
    最后栈空才算有效——剩下的左括号没闭合也是无效。
    """
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            return False
    return not stack


# 自测
assert is_valid("()") is True
assert is_valid("()[]{}") is True
assert is_valid("(]") is False
assert is_valid("([)]") is False
assert is_valid("{[]}") is True
assert is_valid("") is True
assert is_valid("(") is False
assert is_valid(")") is False
assert is_valid("((()))") is True
assert is_valid("([{}])") is True
assert is_valid("([{}]") is False

if __name__ == "__main__":
    print(is_valid("()[]{}"))
    print(is_valid("([)]"))
    print("All tests passed.")
