"""Day 30: 二叉树的右视图（BFS 层序遍历）

站在二叉树右侧看过去，返回每一层最右边那个节点的值，
从上到下排列。

做法：就是 Day 18 的层序遍历 BFS，每层处理时只记录
最后一个出队的节点。30 天里程碑收尾：BFS（Day 18）和
DFS（Day 19 起一串）是二叉树题的两大骨架。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def right_side_view(root):
    """BFS 层序遍历，每层取最后一个节点。"""
    if root is None:
        return []
    from collections import deque

    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        for i in range(level_size):
            node = queue.popleft()
            if i == level_size - 1:
                result.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return result


def build(values):
    """按层序数组建树，None 表示空位（测试辅助，和前面几天一样）。"""
    from collections import deque

    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    print(right_side_view(build([1, 2, 3, None, 5, None, 4])))
    print(right_side_view(build([1, None, 3])))

    assert right_side_view(build([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
    assert right_side_view(build([1, None, 3])) == [1, 3]
    assert right_side_view(None) == []
    assert right_side_view(build([1])) == [1]
    # 右侧缺位时露出左边的节点：第二层只有 2，第三层只有 5
    assert right_side_view(build([1, 2, 3, 4, None, None, None, 5])) == [1, 3, 4, 5]
    print("All tests passed.")
