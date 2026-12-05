# Day 5：回文判断

## 题目

判断一个字符串或整数是否为回文（正着读和反着读都一样）。

- 字符串判断时忽略大小写和非字母数字字符，例如 `"A man, a plan, a canal: Panama"` 是回文。
- 整数判断时负数不是回文。

## 做法

`is_palindrome` 先把字符串清理成只含小写字母数字的列表，再用双指针从两端向中间比较，遇到不同字符即返回 `False`，全部相等返回 `True`。
`is_palindrome_number` 先排除负数，再把整数转成字符串复用字符串的判断逻辑。

## 运行方法

```bash
python3 day-05/palindrome.py
```

程序内置了 `assert` 自测，全部通过后会打印结果并输出 `All tests passed!`。
