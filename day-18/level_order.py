"""Day 18: 二叉树层序遍历（BFS + 队列）

按层从上到下、每层从左到右返回节点值，
结果是 list[list[int]]，一层一个子列表。
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def level_order(root):
    """层序遍历，返回 [[第0层], [第1层], ...]。"""
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        level = []
        # 先记下这一层有几个节点，只处理这么多，
        # 这一轮新入队的子节点属于下一层。
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


def build(values):
    """按层序数组建树，None 表示空位（测试辅助）。"""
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
    # 经典示例: 3 / 9,20 / 15,7
    print(level_order(build([3, 9, 20, None, None, 15, 7])))
    # 单节点
    print(level_order(build([1])))

    assert level_order(build([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert level_order(build([1])) == [[1]]
    assert level_order(None) == []
    assert level_order(build([])) == []
    # 只有左孩子的链
    assert level_order(build([1, 2, None, 3])) == [[1], [2], [3]]
    # 满二叉树
    assert level_order(build([1, 2, 3, 4, 5, 6, 7])) == [[1], [2, 3], [4, 5, 6, 7]]
    print("All tests passed.")
