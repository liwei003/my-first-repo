"""Day 14: 无重复字符的最长子串（Longest Substring Without Repeating Characters，滑动窗口）

给定一个字符串 s，找出其中不含重复字符的最长子串的长度。

例如 s = "abcabcbb"，最长的是 "abc"，长度 3；
s = "bbbbb"，最长的是 "b"，长度 1；
s = "pwwkew"，最长的是 "wke"，长度 3。
"""


def length_of_longest_substring(s):
    """滑动窗口，O(n) 时间、O(min(n, 字符集大小)) 空间。

    用 left 和 right 维护一个窗口 [left, right]，窗口内始终没有重复字符。
    字典 last_seen 记每个字符最近一次出现的位置：right 每往右走一步，
    若当前字符在窗口内出现过，就把 left 直接跳到它上次位置的下一格，
    而不是一格一格往右挪。窗口长度 right - left + 1 的最大值就是答案。
    """
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


# 自测
assert length_of_longest_substring("") == 0
assert length_of_longest_substring("a") == 1
assert length_of_longest_substring("abcabcbb") == 3
assert length_of_longest_substring("bbbbb") == 1
assert length_of_longest_substring("pwwkew") == 3
assert length_of_longest_substring("abcdef") == 6
assert length_of_longest_substring("abba") == 2
assert length_of_longest_substring("tmmzuxt") == 5
assert length_of_longest_substring("中文中文测") == 3

if __name__ == "__main__":
    print(length_of_longest_substring("abcabcbb"))
    print(length_of_longest_substring("pwwkew"))
    print("All tests passed.")
