# Day 4: 二分查找

## 做法

在有序列表中查找目标值：

1. 取区间 `[left, right]` 的中间元素 `mid`。
2. 若 `arr[mid] == target`，返回 `mid`。
3. 若 `arr[mid] < target`，目标只可能在右半区，`left = mid + 1`。
4. 若 `arr[mid] > target`，目标只可能在左半区，`right = mid - 1`。
5. 区间为空仍未找到，返回 `-1`。

时间复杂度 O(log n)，空间复杂度 O(1)。前提是列表已按升序排列。

## 运行方法

```bash
python3 day-04/binary_search.py
```

输出：

```text
3
-1
All tests passed.
```

文件内含少量 `assert` 自测，覆盖找到首尾元素、未找到、空列表和单元素列表的情况。
