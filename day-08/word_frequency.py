"""Day 8: 字典统计（word frequency）

用字典统计一段文本中每个单词出现的次数：
忽略大小写，去掉标点，只按单词计数。
"""


def word_frequency(text):
    """返回 {单词: 出现次数}，单词统一转为小写。"""
    counts = {}
    word = []
    for ch in text.lower():
        if ch.isalnum():
            word.append(ch)
        elif word:
            key = "".join(word)
            counts[key] = counts.get(key, 0) + 1
            word = []
    if word:
        key = "".join(word)
        counts[key] = counts.get(key, 0) + 1
    return counts


def most_common(text, n=3):
    """返回出现次数最多的前 n 个 (单词, 次数)，按次数降序、单词升序排列。"""
    counts = word_frequency(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


# 自测
assert word_frequency("") == {}
assert word_frequency("hello") == {"hello": 1}
assert word_frequency("Hello hello HELLO") == {"hello": 3}
assert word_frequency("one, two; one.") == {"one": 2, "two": 1}
assert word_frequency("a b a c b a") == {"a": 3, "b": 2, "c": 1}
assert most_common("a b a c b a") == [("a", 3), ("b", 2), ("c", 1)]
assert most_common("dog cat dog bird cat dog", 2) == [("dog", 3), ("cat", 2)]

if __name__ == "__main__":
    text = "The cat sat on the mat, the cat slept."
    print(word_frequency(text))
    print(most_common(text))
    print("All tests passed.")
